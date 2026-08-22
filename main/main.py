"""
WellNect - FastAPI Application
"""

from fastapi import Depends, FastAPI
from sqlalchemy import text
from sqlalchemy.orm import Session

from database import get_db
from model import Hospital
from service_model import Service
from availability_model import HospitalServiceAvailability


app = FastAPI(
    title="WellNect API",
    description="Hospital Service Comparison and Navigation Platform",
    version="1.0.0",
)


# ------------------------------------------------------------
# General
# ------------------------------------------------------------

@app.get("/", tags=["General"])
def home():
    return {
        "project": "WellNect",
        "tagline": "Find. Compare. Connect.",
        "status": "API is running successfully",
    }


@app.get("/health", tags=["General"])
def health_check():
    return {
        "status": "healthy",
        "message": "WellNect backend is running successfully",
    }


@app.get("/about", tags=["General"])
def about():
    return {
        "name": "WellNect",
        "version": "1.0.0",
        "purpose": "Hospital Service Comparison and Navigation",
    }


# ------------------------------------------------------------
# Database
# ------------------------------------------------------------

@app.get("/health/database", tags=["Database"])
def database_health(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))

        return {
            "status": "healthy",
            "database": "PostgreSQL",
        }

    except Exception:
        return {
            "status": "unhealthy",
            "database": "PostgreSQL",
        }


@app.get("/database/status", tags=["Database"])
def database_status(db: Session = Depends(get_db)):
    """
    Return database integration status and record counts.
    """

    try:
        hospitals_count = db.query(Hospital).count()
        services_count = db.query(Service).count()
        availability_count = (
            db.query(HospitalServiceAvailability).count()
        )

        return {
            "status": "healthy",
            "database": "PostgreSQL",
            "tables": {
                "hospitals": hospitals_count,
                "services": services_count,
                "availability": availability_count,
            },
        }

    except Exception as error:
        return {
            "status": "unhealthy",
            "database": "PostgreSQL",
            "error": str(error),
        }


# ------------------------------------------------------------
# Hospitals
# ------------------------------------------------------------

@app.get("/hospitals", tags=["Hospitals"])
def get_hospitals(db: Session = Depends(get_db)):
    hospitals = (
        db.query(Hospital)
        .order_by(Hospital.id)
        .all()
    )

    return hospitals


@app.get("/hospitals/{hospital_id}", tags=["Hospitals"])
def get_hospital(
    hospital_id: int,
    db: Session = Depends(get_db),
):
    hospital = (
        db.query(Hospital)
        .filter(Hospital.id == hospital_id)
        .first()
    )

    if hospital is None:
        return {
            "status": "not_found",
            "message": f"Hospital {hospital_id} was not found.",
        }

    return hospital


@app.get("/hospitals/city/{city}", tags=["Hospitals"])
def get_hospitals_by_city(
    city: str,
    db: Session = Depends(get_db),
):
    return (
        db.query(Hospital)
        .filter(Hospital.city.ilike(city))
        .order_by(Hospital.rating.desc())
        .all()
    )