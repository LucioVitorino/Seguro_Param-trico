
from fastapi import APIRouter

from backend.app.schemas.weather import PrecipitationObservation

router = APIRouter(
    prefix="/weather",
    tags=["Weather"]
)


@router.post("/observations")
def register_observation(
    observation: PrecipitationObservation
):
    return {
        "status": "validated",
        "message": "Observação de precipitação validada com sucesso.",
        "observation": observation
    }
