
from datetime import datetime

from sqlalchemy import (
    DateTime,
    ForeignKey,
    Integer,
    JSON,
    String,
    func
)
from sqlalchemy.orm import Mapped, mapped_column

from backend.app.models.base import Base


class DataQualityIssue(Base):
    __tablename__ = "data_quality_issues"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True
    )

    existing_observation_id: Mapped[int] = mapped_column(
        ForeignKey("weather_observations.id"),
        nullable=False
    )

    source: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    source_record_id: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )

    issue_type: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )

    description: Mapped[str] = mapped_column(
        String(500),
        nullable=False
    )

    received_payload: Mapped[dict] = mapped_column(
        JSON,
        nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )
