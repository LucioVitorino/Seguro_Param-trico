
from fastapi import FastAPI

app = FastAPI(
    title="Nossa Seguros API",
    description="API do MVP de Seguro Paramétrico Agrícola",
    version="0.1.0"
)


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "message": "Nossa Seguros API está operacional"
    }

from backend.app.api.routes.weather import router as weather_router

app.include_router(weather_router)