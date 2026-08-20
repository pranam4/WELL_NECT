
"""
WellNect - Database Models

Member 1:
    Hospital Data Model

This module defines the SQLAlchemy database models
used throughout the WellNect project.
"""

from datetime import datetime

from sqlalchemy import DateTime, Float, Integer, String, Text
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


# ============================================================
# 1. SQLALCHEMY BASE
# ============================================================

class Base(DeclarativeBase):
    """
    Base class for all WellNect database models.
    """

    pass


# ============================================================
# 2. HOSPITAL MODEL
# ============================================================

class Hospital(Base):
    """
    Hospital information stored in the WellNect database.

    Member 1 required fields:

        - ID
        - Name
        - Address
        - City
        - Latitude
        - Longitude
        - Contact
        - Rating

    Additional field:

        - created_at
    """

    __tablename__ = "hospitals"

    # ========================================================
    # HOSPITAL ID
    # ========================================================

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True,
    )

    # ========================================================
    # HOSPITAL NAME
    # ========================================================

    name: Mapped[str] = mapped_column(
        String(200),
        nullable=False,
        index=True,
    )

    # ========================================================
    # ADDRESS
    # ========================================================

    address: Mapped[str] = mapped_column(
        Text,
        nullable=False,
    )

    # ========================================================
    # CITY
    # ========================================================

    city: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
        index=True,
    )

    # ========================================================
    # LATITUDE
    # ========================================================

    latitude: Mapped[float] = mapped_column(
        Float,
        nullable=False,
    )

    # ========================================================
    # LONGITUDE
    # ========================================================

    longitude: Mapped[float] = mapped_column(
        Float,
        nullable=False,
    )

    # ========================================================
    # CONTACT
    # ========================================================

    contact: Mapped[str] = mapped_column(
        String(30),
        nullable=False,
    )

    # ========================================================
    # RATING
    # ========================================================

    rating: Mapped[float] = mapped_column(
        Float,
        nullable=False,
        default=0.0,
    )

    # ========================================================
    # CREATED AT
    # ========================================================

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        default=datetime.utcnow,
    )

    # ========================================================
    # STRING REPRESENTATION
    # ========================================================

    def __repr__(self) -> str:
        return (
            f"Hospital("
            f"id={self.id}, "
            f"name={self.name!r}, "
            f"city={self.city!r}, "
            f"rating={self.rating}"
            f")"
        )

