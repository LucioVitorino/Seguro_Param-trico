
import logging
from datetime import date, timedelta
from typing import Literal

from fastapi import APIRouter, HTTPException, Response
from httpx import HTTPError

from backend.app.schemas.weather import PrecipitationObservation
from backend.app.services.weather_service import (
    save_observation,
    ObservationConflict
)
from backend.app.services.weather_import_service import (
    import_open_meteo_data,
    import_open_meteo_historical_data
)
from backend.app.services.precipitation_service import (
    calculate_campaign_precipitation
)
from backend.app.services.historical_comparison_service import (
    compare_campaign_with_history
)
from backend.app.indicators.precipitation_indicators import (
    calculate_precipitation_indicators
)


logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/weather",
    tags=["Weather"]
)


@router.post("/observations")
def create_observation(
    observation: PrecipitationObservation,
    response: Response
):
    try:
        saved_observation, result = save_observation(observation)

        if result == "duplicate":
            response.status_code = 200
            message = "Observação já existente. Nenhum novo registo foi criado."
        else:
            response.status_code = 201
            message = "Observação meteorológica registada com sucesso."

        return {
            "status": "success",
            "message": message,
            "result": {
                "id": saved_observation.id,
                "source": saved_observation.source,
                "location_id": saved_observation.location_id,
                "observed_at": saved_observation.observed_at,
                "value": saved_observation.value,
                "unit": saved_observation.unit,
                "data_origin": saved_observation.data_origin
            }
        }

    except ObservationConflict as error:
        raise HTTPException(
            status_code=409,
            detail=str(error)
        )

    except Exception:
        logger.exception("Erro inesperado ao guardar observação meteorológica")
        raise HTTPException(
            status_code=500,
            detail="Erro interno ao guardar a observação meteorológica."
        )


@router.post("/import/open-meteo")
def import_open_meteo(
    latitude: float,
    longitude: float,
    location_id: str,
    start_date: date,
    end_date: date
):
    if start_date > end_date:
        raise HTTPException(
            status_code=422,
            detail="A data inicial não pode ser posterior à data final."
        )

    if (end_date - start_date).days > 30:
        raise HTTPException(
            status_code=422,
            detail="O intervalo máximo permitido é de 31 dias."
        )

    if not -90 <= latitude <= 90:
        raise HTTPException(
            status_code=422,
            detail="Latitude inválida."
        )

    if not -180 <= longitude <= 180:
        raise HTTPException(
            status_code=422,
            detail="Longitude inválida."
        )

    try:
        result = import_open_meteo_data(
            latitude=latitude,
            longitude=longitude,
            location_id=location_id,
            start_date=start_date,
            end_date=end_date
        )

        return {
            "status": "success",
            "message": "Importação meteorológica concluída.",
            "result": result
        }

    except HTTPError:
        logger.exception("Erro na comunicação com a Open-Meteo")
        raise HTTPException(
            status_code=502,
            detail="Não foi possível obter dados da fonte meteorológica."
        )

    except ValueError as error:
        raise HTTPException(
            status_code=422,
            detail=str(error)
        )

    except Exception:
        logger.exception("Erro inesperado na importação meteorológica")
        raise HTTPException(
            status_code=500,
            detail="Erro interno durante a importação meteorológica."
        )


@router.get("/campaign-summary")
def get_campaign_summary(
    location_id: str,
    source: str,
    data_origin: Literal["observed", "reanalysis"],
    start_date: date,
    end_date: date
):
    if start_date > end_date:
        raise HTTPException(
            status_code=422,
            detail="A data inicial não pode ser posterior à data final."
        )

    try:
        result = calculate_campaign_precipitation(
            location_id=location_id,
            source=source,
            data_origin=data_origin,
            start_date=start_date,
            end_date=end_date
        )

        return {
            "status": "success",
            "message": "Resumo da campanha calculado com sucesso.",
            "result": result
        }

    except ValueError as error:
        raise HTTPException(
            status_code=422,
            detail=str(error)
        )

    except Exception:
        logger.exception("Erro ao calcular resumo da campanha")
        raise HTTPException(
            status_code=500,
            detail="Erro interno ao calcular o resumo da campanha."
        )


@router.get("/historical-comparison")
def get_historical_comparison(
    location_id: str,
    source: str,
    data_origin: Literal["observed", "reanalysis"],
    start_date: date,
    end_date: date,
    baseline_start_year: int,
    baseline_end_year: int
):
    if start_date > end_date:
        raise HTTPException(
            status_code=422,
            detail="A data inicial não pode ser posterior à data final."
        )

    if (end_date - start_date).days > 30:
        raise HTTPException(
            status_code=422,
            detail="O intervalo máximo permitido é de 31 dias."
        )

    try:
        result = compare_campaign_with_history(
            location_id=location_id,
            source=source,
            data_origin=data_origin,
            start_date=start_date,
            end_date=end_date,
            baseline_start_year=baseline_start_year,
            baseline_end_year=baseline_end_year
        )

        comparison = result["comparison"]
        current = result["current_campaign"]
        historical = result["historical_period"]

        historical_data_complete = (
            historical["total_campaigns"] > 0
            and historical["complete_campaigns"]
            == historical["total_campaigns"]
        )

        if (
            comparison["available"]
            and current["is_complete"]
            and historical_data_complete
        ):
            result["indicators"] = {
                "available": True,
                **calculate_precipitation_indicators(
                    current_total_mm=current["total_precipitation_mm"],
                    historical_average_mm=comparison["historical_average_mm"]
                )
            }
        else:
            result["indicators"] = {
                "available": False,
                "message": (
                    "Indicadores indisponíveis: existem dados incompletos "
                    "ou uma comparação histórica não disponível."
                )
            }

        return {
            "status": "success",
            "message": "Comparação histórica concluída.",
            "result": result
        }

    except ValueError as error:
        raise HTTPException(
            status_code=422,
            detail=str(error)
        )

    except Exception:
        logger.exception("Erro ao comparar campanha com histórico")
        raise HTTPException(
            status_code=500,
            detail="Erro interno ao realizar a comparação histórica."
        )


@router.post("/import/open-meteo-historical")
def import_open_meteo_historical(
    latitude: float,
    longitude: float,
    location_id: str,
    campaign_start: date,
    campaign_end: date,
    baseline_start_year: int,
    baseline_end_year: int
):
    if not -90 <= latitude <= 90:
        raise HTTPException(
            status_code=422,
            detail="Latitude inválida."
        )

    if not -180 <= longitude <= 180:
        raise HTTPException(
            status_code=422,
            detail="Longitude inválida."
        )

    if campaign_start > campaign_end:
        raise HTTPException(
            status_code=422,
            detail="A data inicial da campanha não pode ser posterior à data final."
        )

    if (campaign_end - campaign_start).days > 30:
        raise HTTPException(
            status_code=422,
            detail="O intervalo máximo permitido é de 31 dias."
        )

    try:
        result = import_open_meteo_historical_data(
            latitude=latitude,
            longitude=longitude,
            location_id=location_id,
            campaign_start=campaign_start,
            campaign_end=campaign_end,
            baseline_start_year=baseline_start_year,
            baseline_end_year=baseline_end_year
        )

        return {
            "status": "success",
            "message": "Importação histórica concluída.",
            "result": result
        }

    except HTTPError:
        logger.exception("Erro na comunicação com a Open-Meteo")
        raise HTTPException(
            status_code=502,
            detail="Não foi possível obter dados históricos da fonte meteorológica."
        )

    except ValueError as error:
        raise HTTPException(
            status_code=422,
            detail=str(error)
        )

    except Exception:
        logger.exception("Erro inesperado na importação histórica")
        raise HTTPException(
            status_code=500,
            detail="Erro interno durante a importação histórica."
        )
