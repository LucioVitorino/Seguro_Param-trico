
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from backend.app.core.database import engine
from backend.app.models.weather import WeatherObservation
from backend.app.models.data_quality import DataQualityIssue
from backend.app.schemas.weather import PrecipitationObservation


class ObservationConflict(Exception):
    """Indica que um identificador existente recebeu dados diferentes."""


def observations_are_equal(
    existing: WeatherObservation,
    incoming: PrecipitationObservation
) -> bool:

    fields = [
        "source",
        "location_id",
        "latitude",
        "longitude",
        "observed_at",
        "variable",
        "value",
        "unit",
        "data_origin",
        "source_record_id"
    ]

    return all(
        getattr(existing, field) == getattr(incoming, field)
        for field in fields
    )


def register_quality_issue(
    session: Session,
    existing: WeatherObservation,
    incoming: PrecipitationObservation
):
    issue = DataQualityIssue(
        existing_observation_id=existing.id,
        source=incoming.source,
        source_record_id=incoming.source_record_id,
        issue_type="conflicting_duplicate",
        description=(
            "O identificador já existe, mas os dados recebidos "
            "são diferentes dos dados originalmente registados."
        ),
        received_payload=incoming.model_dump(mode="json")
    )

    session.add(issue)
    session.commit()


def save_observation(
    observation: PrecipitationObservation
):
    with Session(engine) as session:

        statement = select(WeatherObservation).where(
            WeatherObservation.source == observation.source,
            WeatherObservation.source_record_id
            == observation.source_record_id
        )

        existing = session.scalar(statement)

        # Verificar se o identificador já existe
        if existing is not None:

            if observations_are_equal(existing, observation):
                return existing, "duplicate"

            register_quality_issue(
                session,
                existing,
                observation
            )

            raise ObservationConflict(
                "O identificador já existe com dados diferentes."
            )

        # Criar uma nova observação
        db_observation = WeatherObservation(
            source=observation.source,
            location_id=observation.location_id,
            latitude=observation.latitude,
            longitude=observation.longitude,
            observed_at=observation.observed_at,
            variable=observation.variable,
            value=observation.value,
            unit=observation.unit,
            data_origin=observation.data_origin,
            source_record_id=observation.source_record_id
        )

        session.add(db_observation)

        try:
            session.commit()

        except IntegrityError:
            # Outra operação pode ter inserido o mesmo registo
            # entretanto. Recuperamos a sessão e verificamos.
            session.rollback()

            existing = session.scalar(statement)

            if existing is None:
                raise

            if observations_are_equal(existing, observation):
                return existing, "duplicate"

            register_quality_issue(
                session,
                existing,
                observation
            )

            raise ObservationConflict(
                "O identificador já existe com dados diferentes."
            )

        session.refresh(db_observation)

        return db_observation, "created"
