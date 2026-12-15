
from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator


class PrecipitationObservation(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    source: str = Field(min_length=2, max_length=100)
    location_id: str = Field(min_length=2, max_length=100)

    latitude: float = Field(ge=-90, le=90)
    longitude: float = Field(ge=-180, le=180)

    observed_at: datetime

    variable: Literal["precipitation"] = "precipitation"
    value: float = Field(ge=0)
    unit: Literal["mm"] = "mm"

    data_origin: Literal["observed","reanalysis", "simulated"]

    source_record_id: str = Field(min_length=1, max_length=150)

    @field_validator("observed_at")
    @classmethod
    def validate_observed_at(cls, value: datetime) -> datetime:
        if value.tzinfo is None or value.utcoffset() is None:
            raise ValueError("A data da observação deve incluir fuso horário")

        return value
