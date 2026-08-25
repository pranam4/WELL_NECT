"""
WellNect - FastAPI Application

Member 1:
    FastAPI foundation

Member 2:
    Hospital search API

Member 3:
    Service availability filter API

Member 8:
    Hospital comparison API

Member 9:
    Location foundation

Member 10:
    Nearby hospital logic

Member 11:
    Smart hospital ranking
"""

from fastapi import (
    Depends,
    FastAPI,
    HTTPException,
    Query,
)

from sqlalchemy import text
from sqlalchemy.orm import Session

from database import get_db
from model import Hospital

from hospital_search import search_hospitals

from availability_search import (
    find_hospitals_by_services,
)

from comparison_engine import (
    compare_hospitals,
)

from location_service import (
    get_location_data,
)

from nearby_hospitals import (
    find_nearby_hospitals,
)

from ranking_engine import (
    rank_hospitals,
)


# ============================================================
# FastAPI Application
# ============================================================

app = FastAPI(
    title="WellNect API",
    description=(
        "Hospital Service Comparison and Navigation Platform"
    ),
    version="1.0.0",
)


# ============================================================
# General
# ============================================================

@app.get(
    "/",
    tags=["General"],
)
def home():

    return {
        "project": "WellNect",
        "tagline": "Find. Compare. Connect.",
        "status": "API is running successfully",
    }


@app.get(
    "/health",
    tags=["General"],
)
def health_check():

    return {
        "status": "healthy",
        "message": "WellNect backend is running successfully",
    }


@app.get(
    "/about",
    tags=["General"],
)
def about():

    return {
        "name": "WellNect",
        "version": "1.0.0",
        "purpose": (
            "Hospital Service Comparison and Navigation"
        ),
    }


# ============================================================
# Database
# ============================================================

@app.get(
    "/health/database",
    tags=["Database"],
)
def database_health(
    db: Session = Depends(get_db),
):
    """
    Check whether the PostgreSQL database is reachable.
    """

    try:

        db.execute(text("SELECT 1"))

        return {
            "status": "healthy",
            "database": "PostgreSQL",
        }

    except Exception as error:

        return {
            "status": "unhealthy",
            "database": "PostgreSQL",
            "error": str(error),
        }


@app.get(
    "/database/status",
    tags=["Database"],
)
def database_status(
    db: Session = Depends(get_db),
):
    """
    Return database integration status and record counts.
    """

    try:

        db.execute(text("SELECT 1"))

        hospital_count = (
            db.query(Hospital).count()
        )

        from service_model import Service

        from availability_model import (
            HospitalServiceAvailability,
        )

        service_count = (
            db.query(Service).count()
        )

        availability_count = (
            db.query(
                HospitalServiceAvailability
            ).count()
        )

        return {
            "status": "healthy",
            "database": "PostgreSQL",
            "records": {
                "hospitals": hospital_count,
                "services": service_count,
                "availability_mappings": (
                    availability_count
                ),
            },
        }

    except Exception as error:

        return {
            "status": "unhealthy",
            "database": "PostgreSQL",
            "error": str(error),
        }


# ============================================================
# Hospitals
# ============================================================

@app.get(
    "/hospitals",
    tags=["Hospitals"],
)
def get_hospitals(
    db: Session = Depends(get_db),
):
    """
    Return all hospitals.
    """

    hospitals = (
        db.query(Hospital)
        .order_by(Hospital.id)
        .all()
    )

    return hospitals


# ============================================================
# Member 2 - Hospital Search
#
# IMPORTANT:
# This route must be BEFORE
# /hospitals/{hospital_id}
# ============================================================

@app.get(
    "/hospitals/search",
    tags=["Hospitals"],
)
def search_hospital_endpoint(
    search: str | None = None,
    city: str | None = None,
    db: Session = Depends(get_db),
):
    """
    Search hospitals by name, city,
    address, or contact.
    """

    return search_hospitals(
        db=db,
        search=search,
        city=city,
    )


# ============================================================
# Member 3 - Service Availability Search
# ============================================================

@app.get(
    "/availability/search",
    tags=["Availability"],
)
def search_availability_endpoint(
    services: list[str] = Query(
        ...,
        description=(
            "Required services. "
            "Example: MRI, Emergency"
        ),
    ),
    db: Session = Depends(get_db),
):
    """
    Find hospitals where ALL requested services
    are marked as Available.
    """

    return find_hospitals_by_services(
        db=db,
        services=services,
    )


# ============================================================
# Member 8 - Hospital Comparison
#
# IMPORTANT:
# This route must be BEFORE
# /hospitals/{hospital_id}
# ============================================================

@app.get(
    "/hospitals/compare",
    tags=["Hospitals"],
)
def compare_hospital_endpoint(
    ids: list[int] = Query(
        ...,
        description=(
            "Hospital IDs to compare. "
            "Minimum 2 and maximum 4."
        ),
    ),
    services: list[str] | None = Query(
        None,
        description=(
            "Optional requested medical services. "
            "Example: MRI, Emergency"
        ),
    ),
    db: Session = Depends(get_db),
):
    """
    Compare 2 to 4 hospitals.
    """

    try:

        return compare_hospitals(
            db=db,
            hospital_ids=ids,
            services=services,
        )

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error),
        )


# ============================================================
# Member 9 - Location Foundation
# ============================================================

@app.get(
    "/location",
    tags=["Location"],
)
def location_endpoint(
    latitude: float = Query(
        ...,
        description="User latitude",
    ),
    longitude: float = Query(
        ...,
        description="User longitude",
    ),
    db: Session = Depends(get_db),
):
    """
    Accept user latitude and longitude
    and return hospital coordinates stored
    in the database.
    """

    return get_location_data(
        db=db,
        latitude=latitude,
        longitude=longitude,
    )


# ============================================================
# Member 10 - Nearby Hospitals
#
# IMPORTANT:
# This route must be BEFORE
# /hospitals/{hospital_id}
# ============================================================

@app.get(
    "/hospitals/nearby",
    tags=["Location"],
)
def nearby_hospitals_endpoint(
    latitude: float = Query(
        ...,
        description="User latitude",
    ),
    longitude: float = Query(
        ...,
        description="User longitude",
    ),
    radius_km: float = Query(
        ...,
        gt=0,
        description=(
            "Search radius in kilometres. "
            "Example: 5, 10, 25, 50"
        ),
    ),
    db: Session = Depends(get_db),
):
    """
    Find hospitals within the radius selected
    by the user.
    """

    try:

        return find_nearby_hospitals(
            db=db,
            latitude=latitude,
            longitude=longitude,
            radius_km=radius_km,
        )

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error),
        )


# ============================================================
# Member 11 - Smart Hospital Ranking
#
# IMPORTANT:
# This route must be BEFORE
# /hospitals/{hospital_id}
# ============================================================

@app.get(
    "/hospitals/ranked",
    tags=["Recommendation"],
)
def ranked_hospital_endpoint(
    latitude: float = Query(
        ...,
        description="User latitude",
    ),
    longitude: float = Query(
        ...,
        description="User longitude",
    ),
    radius_km: float = Query(
        ...,
        gt=0,
        description=(
            "Search radius in kilometres. "
            "Example: 5, 10, 25, 50"
        ),
    ),
    services: list[str] = Query(
        ...,
        description=(
            "Required medical services. "
            "Example: MRI, Emergency"
        ),
    ),
    db: Session = Depends(get_db),
):
    """
    Rank hospitals according to:

    1. Service suitability
    2. Distance
    3. Hospital rating

    Hospitals must have ALL requested services
    marked as Available.
    """

    try:

        return rank_hospitals(
            db=db,
            latitude=latitude,
            longitude=longitude,
            radius_km=radius_km,
            services=services,
        )

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error),
        )


# ============================================================
# Get Hospital By ID
# ============================================================

@app.get(
    "/hospitals/{hospital_id}",
    tags=["Hospitals"],
)
def get_hospital(
    hospital_id: int,
    db: Session = Depends(get_db),
):
    """
    Return a hospital using its ID.
    """

    hospital = (
        db.query(Hospital)
        .filter(
            Hospital.id == hospital_id
        )
        .first()
    )

    if hospital is None:

        return {
            "status": "not_found",
            "message": (
                f"Hospital {hospital_id} "
                "was not found."
            ),
        }

    return hospital


# ============================================================
# Hospitals By City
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
    Return hospitals located in a specific city.
    """

    return (
        db.query(Hospital)
        .filter(
            Hospital.city.ilike(city)
        )
        .order_by(
            Hospital.rating.desc()
        )
        .all()
    )