
"""
WellNect - FastAPI Application

Main entry point for the WellNect backend.

Responsibilities:
    - Create the FastAPI application
    - Provide general API endpoints
    - Check database health
    - Read hospital data from PostgreSQL
"""

from fastapi import Depends, FastAPI
from sqlalchemy import text
from sqlalchemy.orm import Session

from database import get_db
from model import Hospital


# ============================================================
# 1. APPLICATION CONFIGURATION
# ============================================================

app = FastAPI(
    title="WellNect API",
    description=(
        "WellNect is a hospital service comparison and navigation "
        "platform that helps users find, compare, and connect with "
        "suitable hospitals."
    ),
    version="1.0.0",
)


# ============================================================
# 2. ROOT ENDPOINT
# ============================================================

@app.get("/", tags=["General"])
def home():
    """
    Welcome endpoint for the WellNect API.
    """

    return {
        "project": "WellNect",
        "tagline": "Find. Compare. Connect.",
        "description": (
            "Hospital Service Comparison and Navigation Platform"
        ),
        "status": "API is running successfully",
    }


# ============================================================
# 3. APPLICATION HEALTH CHECK
# ============================================================

@app.get("/health", tags=["General"])
def health_check():
    """
    Checks whether the WellNect backend is running.
    """

    return {
        "status": "healthy",
        "message": "WellNect backend is running successfully",
    }


# ============================================================
# 4. DATABASE HEALTH CHECK
# ============================================================

@app.get("/health/database", tags=["Database"])
def database_health_check(
    db: Session = Depends(get_db),
):
    """
    Checks whether FastAPI can communicate with PostgreSQL.
    """

    try:
        db.execute(text("SELECT 1"))

        return {
            "status": "healthy",
            "database": "PostgreSQL",
            "message": "Database connection successful",
        }

    except Exception:
        return {
            "status": "unhealthy",
            "database": "PostgreSQL",
            "message": "Database connection failed",
        }


# ============================================================
# 5. PROJECT INFORMATION
# ============================================================

@app.get("/about", tags=["General"])
def about():
    """
    Provides basic information about WellNect.
    """

    return {
        "name": "WellNect",
        "version": "1.0.0",
        "purpose": "Hospital Service Comparison and Navigation",
        "features": [
            "Hospital Search",
            "Service Availability",
            "Hospital Comparison",
            "Smart Recommendations",
            "Location-Based Search",
            "Route Navigation",
        ],
    }


# ============================================================
# 6. GET ALL HOSPITALS
# ============================================================

@app.get("/hospitals", tags=["Hospitals"])
def get_hospitals(
    db: Session = Depends(get_db),
):
    """
    Returns all hospitals stored in PostgreSQL.
    """

    hospitals = (
        db.query(Hospital)
        .order_by(Hospital.id)
        .all()
    )

    return [
        {
            "id": hospital.id,
            "name": hospital.name,
            "address": hospital.address,
            "city": hospital.city,
            "latitude": hospital.latitude,
            "longitude": hospital.longitude,
            "contact": hospital.contact,
            "rating": hospital.rating,
            "created_at": hospital.created_at,
        }
        for hospital in hospitals
    ]


# ============================================================
# 7. GET HOSPITAL BY ID
# ============================================================

@app.get("/hospitals/{hospital_id}", tags=["Hospitals"])
def get_hospital(
    hospital_id: int,
    db: Session = Depends(get_db),
):
    """
    Returns one hospital using its database ID.
    """

    hospital = (
        db.query(Hospital)
        .filter(Hospital.id == hospital_id)
        .first()
    )

    if hospital is None:
        return {
            "status": "not_found",
            "message": (
                f"Hospital with ID {hospital_id} "
                "was not found."
            ),
        }

    return {
        "id": hospital.id,
        "name": hospital.name,
        "address": hospital.address,
        "city": hospital.city,
        "latitude": hospital.latitude,
        "longitude": hospital.longitude,
        "contact": hospital.contact,
        "rating": hospital.rating,
        "created_at": hospital.created_at,
    }


# ============================================================
# 8. SEARCH HOSPITALS BY CITY
# ============================================================

@app.get(
    "/hospitals/city/{city}",
    tags=["Hospitals"],
)
def get_hospitals_by_city(
    city: str,
    db: Session = Depends(get_db),
):
    """
    Returns hospitals located in a specific city.
    """

    hospitals = (
        db.query(Hospital)
        .filter(Hospital.city.ilike(city))
        .order_by(Hospital.rating.desc())
        .all()
    )

    return [
        {
            "id": hospital.id,
            "name": hospital.name,
            "address": hospital.address,
            "city": hospital.city,
            "latitude": hospital.latitude,
            "longitude": hospital.longitude,
            "contact": hospital.contact,
            "rating": hospital.rating,
        }
        for hospital in hospitals
    ]

