
from collections import defaultdict
from datetime import date, datetime, time, timedelta
from zoneinfo import ZoneInfo

from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.app.core.database import engine
from backend.app.models.weather import WeatherObservation


LUANDA_TZ = ZoneInfo("Africa/Luanda")


def calculate_campaign_precipitation(
    location_id: str,
    source: str,
    data_origin: str,
    start_date: date,
    end_date: date
):
    if start_date > end_date:
        raise ValueError(
            "A data inicial não pode ser posterior à data final."
        )

    if data_origin not in ("observed", "reanalysis"):
        raise ValueError("Origem dos dados inválida.")

    start_datetime = datetime.combine(
        start_date,
        time.min,
        tzinfo=LUANDA_TZ
    )

    end_datetime = datetime.combine(
        end_date + timedelta(days=1),
        time.min,
        tzinfo=LUANDA_TZ
    )

    with Session(engine) as session:
        statement = (
            select(WeatherObservation)
            .where(
                WeatherObservation.location_id == location_id,
                WeatherObservation.source == source,
                WeatherObservation.data_origin == data_origin,
                WeatherObservation.variable == "precipitation",
                WeatherObservation.observed_at >= start_datetime,
                WeatherObservation.observed_at < end_datetime
            )
            .order_by(WeatherObservation.observed_at)
        )

        observations = session.scalars(statement).all()

    daily_records = defaultdict(list)

    for observation in observations:
        if observation.observed_at.tzinfo is None:
            raise ValueError(
                "Foi encontrada uma observação sem fuso horário."
            )

        observation_date = (
            observation.observed_at
            .astimezone(LUANDA_TZ)
            .date()
        )

        daily_records[observation_date].append(observation.value)

    expected_days = (end_date - start_date).days + 1

    valid_days = 0
    duplicate_days = []
    missing_days = []
    daily_values = {}
    partial_total = 0.0

    current_date = start_date

    while current_date <= end_date:
        records = daily_records.get(current_date, [])

        if len(records) == 0:
            missing_days.append(current_date.isoformat())

        elif len(records) > 1:
            duplicate_days.append(current_date.isoformat())

        else:
            daily_values[current_date] = records[0]
            partial_total += records[0]
            valid_days += 1

        current_date += timedelta(days=1)

    coverage = (valid_days / expected_days) * 100

    is_complete = (
        valid_days == expected_days
        and len(duplicate_days) == 0
    )

    # Indicadores de distribuição da precipitação.
    distribution_available = is_complete

    if distribution_available:
        daily_maximum = max(daily_values.values())

        daily_maximum_date = max(
            daily_values,
            key=daily_values.get
        )

        maximum_3_day = max(
            sum(
                daily_values[start_date + timedelta(days=offset + day)]
                for day in range(3)
            )
            for offset in range(expected_days - 2)
        ) if expected_days >= 3 else None

        maximum_5_day = max(
            sum(
                daily_values[start_date + timedelta(days=offset + day)]
                for day in range(5)
            )
            for offset in range(expected_days - 4)
        ) if expected_days >= 5 else None

        dry_days = sum(
            1 for value in daily_values.values()
            if value == 0
        )

        wet_days = expected_days - dry_days

        distribution = {
            "available": True,
            "daily_maximum_mm": round(daily_maximum, 2),
            "daily_maximum_date": daily_maximum_date.isoformat(),
            "maximum_3_day_accumulation_mm": (
                round(maximum_3_day, 2)
                if maximum_3_day is not None else None
            ),
            "maximum_5_day_accumulation_mm": (
                round(maximum_5_day, 2)
                if maximum_5_day is not None else None
            ),
            "dry_days": dry_days,
            "wet_days": wet_days
        }

    else:
        distribution = {
            "available": False,
            "message": (
                "Indicadores de distribuição indisponíveis "
                "devido a dados incompletos ou duplicados."
            )
        }

    return {
        "location_id": location_id,
        "source": source,
        "data_origin": data_origin,
        "campaign": {
            "start_date": start_date.isoformat(),
            "end_date": end_date.isoformat()
        },
        "precipitation": {
            "partial_total_mm": round(partial_total, 2),
            "unit": "mm"
        },
        "data_quality": {
            "expected_days": expected_days,
            "valid_days": valid_days,
            "missing_days": missing_days,
            "duplicate_days": duplicate_days,
            "coverage_percentage": round(coverage, 2),
            "is_complete": is_complete
        },
        "distribution_indicators": distribution
    }
