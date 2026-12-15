
from datetime import date, datetime, time
from zoneinfo import ZoneInfo

import httpx

from backend.app.schemas.weather import PrecipitationObservation


BASE_URL = "https://archive-api.open-meteo.com/v1/archive"


def fetch_daily_precipitation(
    latitude: float,
    longitude: float,
    location_id: str,
    start_date: date,
    end_date: date
):
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "start_date": start_date.isoformat(),
        "end_date": end_date.isoformat(),
        "daily": "precipitation_sum",
        "precipitation_unit": "mm",
        "timezone": "Africa/Luanda",
        "models": "era5"
    }

    with httpx.Client(timeout=30.0) as client:
        response = client.get(BASE_URL, params=params)
        response.raise_for_status()
        data = response.json()

    daily = data.get("daily")

    if not daily:
        raise ValueError("A fonte não devolveu dados diários.")

    dates = daily.get("time", [])
    values = daily.get("precipitation_sum", [])

    if len(dates) != len(values):
        raise ValueError("A resposta meteorológica está incompleta.")

    grid_latitude = float(data.get("latitude", latitude))
    grid_longitude = float(data.get("longitude", longitude))

    observations = []
    skipped = 0

    for day, value in zip(dates, values):

        if value is None:
            skipped += 1
            continue

        observation = PrecipitationObservation(
            source="OPEN_METEO_ERA5",
            location_id=location_id,
            latitude=grid_latitude,
            longitude=grid_longitude,
            observed_at=datetime.combine(
                date.fromisoformat(day),
                time.min,
                tzinfo=ZoneInfo("Africa/Luanda")
            ),
            value=float(value),
            data_origin="reanalysis",
            source_record_id=f"OPEN-METEO-ERA5:{location_id}:{day}"
        )

        observations.append(observation)

    return observations, skipped
