
from datetime import date, timedelta
import calendar

from backend.app.weather.open_meteo import fetch_daily_precipitation
from backend.app.services.weather_service import (
    save_observation,
    ObservationConflict
)


def import_open_meteo_data(
    latitude,
    longitude,
    location_id,
    start_date,
    end_date
):
    observations, skipped = fetch_daily_precipitation(
        latitude=latitude,
        longitude=longitude,
        location_id=location_id,
        start_date=start_date,
        end_date=end_date
    )

    inserted = duplicates = conflicts = 0

    for observation in observations:
        try:
            _, result = save_observation(observation)

            if result == "created":
                inserted += 1
            elif result == "duplicate":
                duplicates += 1

        except ObservationConflict:
            conflicts += 1

    return {
        "source": "OPEN_METEO_ERA5",
        "received": len(observations),
        "inserted": inserted,
        "duplicates": duplicates,
        "conflicts": conflicts,
        "skipped_null_values": skipped
    }


def import_open_meteo_historical_data(
    latitude,
    longitude,
    location_id,
    campaign_start,
    campaign_end,
    baseline_start_year,
    baseline_end_year
):
    if campaign_start > campaign_end:
        raise ValueError("Intervalo da campanha inválido.")

    if baseline_start_year > baseline_end_year:
        raise ValueError("Intervalo histórico inválido.")

    if baseline_end_year >= campaign_start.year:
        raise ValueError(
            "Os anos históricos devem ser anteriores à campanha."
        )

    if baseline_end_year - baseline_start_year > 19:
        raise ValueError(
            "O intervalo histórico máximo permitido é de 20 anos."
        )

    duration = (campaign_end - campaign_start).days

    results = []

    for year in range(
        baseline_start_year,
        baseline_end_year + 1
    ):
        last_day = calendar.monthrange(
            year,
            campaign_start.month
        )[1]

        start_day = min(campaign_start.day, last_day)

        historical_start = date(
            year,
            campaign_start.month,
            start_day
        )

        historical_end = historical_start + timedelta(
            days=duration
        )

        result = import_open_meteo_data(
            latitude=latitude,
            longitude=longitude,
            location_id=location_id,
            start_date=historical_start,
            end_date=historical_end
        )

        results.append({
            "year": year,
            "start_date": historical_start.isoformat(),
            "end_date": historical_end.isoformat(),
            **result
        })

    return {
        "total_years": len(results),
        "total_received": sum(r["received"] for r in results),
        "total_inserted": sum(r["inserted"] for r in results),
        "total_duplicates": sum(r["duplicates"] for r in results),
        "total_conflicts": sum(r["conflicts"] for r in results),
        "total_skipped_null_values": sum(
            r["skipped_null_values"] for r in results
        ),
        "years": results
    }
