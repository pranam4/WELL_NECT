"""
WellNect - Hospital Service Availability Model

Member 3:
    Maps hospitals to medical services
    with availability status.
"""

from datetime import datetime

from sqlalchemy import (
    DateTime,
    ForeignKey,
    Integer,
    String,
    UniqueConstraint,
)
from sqlalchemy.orm import Mapped, mapped_column

from model import Base


class HospitalServiceAvailability(Base):
    """Hospital-to-service availability mapping."""

    __tablename__ = "hospital_service_availability"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True,
    )

    hospital_id: Mapped[int] = mapped_column(
        ForeignKey("hospitals.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    service_id: Mapped[int] = mapped_column(
        ForeignKey("services.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    status: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        default="Unknown",
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        default=datetime.utcnow,
    )

    __table_args__ = (
        UniqueConstraint(
            "hospital_id",
            "service_id",
            name="uq_hospital_service",
        ),
    )

    def __repr__(self) -> str:
        return (
            "HospitalServiceAvailability("
            f"id={self.id}, "
            f"hospital_id={self.hospital_id}, "
            f"service_id={self.service_id}, "
            f"status={self.status!r}"
            ")"
        )