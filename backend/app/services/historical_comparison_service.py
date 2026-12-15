
import calendar
from collections import defaultdict
from datetime import date, datetime, time, timedelta
from statistics import mean
from zoneinfo import ZoneInfo

from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.app.core.database import engine
from backend.app.models.weather import WeatherObservation


LUANDA_TZ = ZoneInfo("Africa/Luanda")


def get_period_summary(
    session: Session,
    location_id: str,
    source: str,
    data_origin: str,
    start_date: date,
    end_date: date
):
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
    missing_days = []
    duplicate_days = []
    total = 0.0

    current_date = start_date

    while current_date <= end_date:
        records = daily_records.get(current_date, [])

        if len(records) == 0:
            missing_days.append(current_date.isoformat())

        elif len(records) > 1:
            duplicate_days.append(current_date.isoformat())

        else:
            total += records[0]
            valid_days += 1

        current_date += timedelta(days=1)

    coverage = (valid_days / expected_days) * 100

    is_complete = (
        valid_days == expected_days
        and len(duplicate_days) == 0
    )

    return {
        "start_date": start_date.isoformat(),
        "end_date": end_date.isoformat(),
        "total_precipitation_mm": round(total, 2),
        "expected_days": expected_days,
        "valid_days": valid_days,
        "missing_days": missing_days,
        "duplicate_days": duplicate_days,
        "coverage_percentage": round(coverage, 2),
        "is_complete": is_complete
    }


def build_historical_start_date(
    campaign_start: date,
    historical_year: int
) -> date:
    last_day = calendar.monthrange(
        historical_year,
        campaign_start.month
    )[1]

    day = min(campaign_start.day, last_day)

    return date(
        historical_year,
        campaign_start.month,
        day
    )


def compare_campaign_with_history(
    location_id: str,
    source: str,
    data_origin: str,
    start_date: date,
    end_date: date,
    baseline_start_year: int,
    baseline_end_year: int
):
    if start_date > end_date:
        raise ValueError(
            "A data inicial não pode ser posterior à data final."
        )

    if data_origin not in ("observed", "reanalysis"):
        raise ValueError("Origem dos dados inválida.")

    if baseline_start_year > baseline_end_year:
        raise ValueError(
            "O ano inicial do histórico não pode ser posterior ao ano final."
        )

    if baseline_end_year >= start_date.year:
        raise ValueError(
            "Os anos históricos devem ser anteriores à campanha analisada."
        )

    if baseline_start_year < 1900:
        raise ValueError("O ano inicial do histórico é inválido.")

    campaign_duration = (end_date - start_date).days

    with Session(engine) as session:
        current_campaign = get_period_summary(
            session=session,
            location_id=location_id,
            source=source,
            data_origin=data_origin,
            start_date=start_date,
            end_date=end_date
        )

        historical_campaigns = []

        for year in range(
            baseline_start_year,
            baseline_end_year + 1
        ):
            historical_start = build_historical_start_date(
                campaign_start=start_date,
                historical_year=year
            )

            historical_end = (
                historical_start + timedelta(days=campaign_duration)
            )

            summary = get_period_summary(
                session=session,
                location_id=location_id,
                source=source,
                data_origin=data_origin,
                start_date=historical_start,
                end_date=historical_end
            )

            summary["year"] = year
            historical_campaigns.append(summary)

    complete_campaigns = [
        campaign
        for campaign in historical_campaigns
        if campaign["is_complete"]
    ]

    historical_average = None
    difference = None
    deviation_percentage = None

    if complete_campaigns:
        historical_average = round(
            mean(
                campaign["total_precipitation_mm"]
                for campaign in complete_campaigns
            ),
            2
        )

    comparison_available = (
        current_campaign["is_complete"]
        and historical_average is not None
    )

    if comparison_available:
        current_total = current_campaign["total_precipitation_mm"]

        difference = round(
            current_total - historical_average,
            2
        )

        if historical_average != 0:
            deviation_percentage = round(
                (difference / historical_average) * 100,
                2
            )

    return {
        "location_id": location_id,
        "source": source,
        "data_origin": data_origin,
        "current_campaign": current_campaign,
        "historical_period": {
            "start_year": baseline_start_year,
            "end_year": baseline_end_year,
            "complete_campaigns": len(complete_campaigns),
            "total_campaigns": len(historical_campaigns),
            "campaigns": historical_campaigns
        },
        "comparison": {
            "available": comparison_available,
            "historical_average_mm": historical_average,
            "difference_mm": difference,
            "deviation_percentage": deviation_percentage
        }
    }
