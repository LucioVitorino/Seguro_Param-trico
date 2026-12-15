
import os
from pathlib import Path
from backend.app.models import Base, WeatherObservation

from dotenv import load_dotenv
from sqlalchemy import create_engine, text


# Localizar e carregar o ficheiro .env na raiz do projecto
PROJECT_ROOT = Path(__file__).resolve().parents[3]
ENV_FILE = PROJECT_ROOT / ".env"

load_dotenv(ENV_FILE)


# Obter a configuração da base de dados
DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise RuntimeError(
        "A variável DATABASE_URL não foi configurada no ficheiro .env"
    )


# Criar o motor de ligação SQLAlchemy
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True
)


# Testar a comunicação com PostgreSQL
def test_connection():
    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))
        return result.scalar_one()

def create_tables():
    Base.metadata.create_all(bind=engine)
