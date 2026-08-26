"""
WellNect - FastAPI Application

Members 1-12:
    Member 1  - FastAPI foundation
    Member 2  - Hospital search
    Member 3  - Service availability
    Member 8  - Hospital comparison
    Member 9  - Location foundation
    Member 10 - Nearby hospital search / radius
    Member 11 - Smart hospital ranking
    Member 12 - Route / navigation

Member 13:
    Frontend integration
    No additional backend authentication required.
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

# ------------------------------------------------------------
# Member 2 - Hospital Search
# ------------------------------------------------------------

from hospital_search import search_hospitals

# ------------------------------------------------------------
# Member 3 - Service Availability
# ------------------------------------------------------------

from availability_search import (
    find_hospitals_by_services,
)

# ------------------------------------------------------------
# Member 8 - Hospital Comparison
# ------------------------------------------------------------

from comparison_engine import (
    compare_hospitals,
)

# ------------------------------------------------------------
# Member 9 / 10 - Location
# ------------------------------------------------------------
#
# These imports assume your location implementation is in
# location_service.py.
#
# If your existing file uses different names, send me that
# file and I will match it exactly.
# ------------------------------------------------------------

try:
    from location_service import (
        get_location,
        find_nearby_hospitals,
    )
except ImportError:
    get_location = None
    find_nearby_hospitals = None

# ------------------------------------------------------------
# Member 11 - Smart Ranking
# ------------------------------------------------------------

try:
    from ranking_service import (
        rank_hospitals,
    )
except ImportError:
    rank_hospitals = None

# ------------------------------------------------------------
# Member 12 - Navigation / Route
# ------------------------------------------------------------

try:
    from route_service import (
        get_route,
    )
except ImportError:
    get_route = None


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
# GENERAL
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
        "members": "1-13",
        "authentication": False,
    }


@app.get(
    "/health",
    tags=["General"],
)
def health_check():
    return {
        "status": "healthy",
        "message": (
            "WellNect backend is running successfully"
        ),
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
        "authentication": (
            "Frontend demo login only"
        ),
    }


# ============================================================
# DATABASE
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
# HOSPITALS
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
# MEMBER 2 - HOSPITAL SEARCH
#
# IMPORTANT:
# This route must appear before:
#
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
# MEMBER 3 - SERVICE AVAILABILITY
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
# MEMBER 8 - HOSPITAL COMPARISON
#
# IMPORTANT:
# This route must appear before:
#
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

    The comparison considers:

    - Hospital information
    - Hospital rating
    - Requested service availability
    - Service match percentage
    - Comparison ranking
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
# MEMBER 9 - LOCATION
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
):
    """
    Return the supplied user location.

    Example:

        /location?latitude=12.9716&longitude=77.5946
    """

    if get_location is not None:

        return get_location(
            latitude=latitude,
            longitude=longitude,
        )

    return {
        "status": "success",
        "latitude": latitude,
        "longitude": longitude,
    }


# ============================================================
# MEMBER 10 - NEARBY HOSPITALS
#
# IMPORTANT:
# This route must appear before:
#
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
    radius: float = Query(
        10.0,
        gt=0,
        description="Search radius in kilometers",
    ),
    db: Session = Depends(get_db),
):
    """
    Find hospitals within the requested radius.
    """

    if find_nearby_hospitals is None:

        raise HTTPException(
            status_code=500,
            detail=(
                "Nearby hospital service is not "
                "available."
            ),
        )

    try:

        return find_nearby_hospitals(
            db=db,
            latitude=latitude,
            longitude=longitude,
            radius=radius,
        )

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error),
        )


# ============================================================
# MEMBER 11 - SMART HOSPITAL RANKING
#
# IMPORTANT:
# This route must appear before:
#
# /hospitals/{hospital_id}
# ============================================================

@app.get(
    "/hospitals/ranked",
    tags=["Recommendation"],
)
def ranked_hospital_endpoint(
    latitude: float | None = Query(
        None,
        description="User latitude",
    ),
    longitude: float | None = Query(
        None,
        description="User longitude",
    ),
    services: list[str] | None = Query(
        None,
        description=(
            "Requested medical services."
        ),
    ),
    radius: float = Query(
        10.0,
        gt=0,
        description="Maximum distance in kilometers",
    ),
    db: Session = Depends(get_db),
):
    """
    Return hospitals ranked using the
    WellNect smart ranking system.
    """

    if rank_hospitals is None:

        raise HTTPException(
            status_code=500,
            detail=(
                "Hospital ranking service is "
                "not available."
            ),
        )

    try:

        return rank_hospitals(
            db=db,
            latitude=latitude,
            longitude=longitude,
            services=services,
            radius=radius,
        )

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error),
        )


# ============================================================
# MEMBER 12 - ROUTE / NAVIGATION
# ============================================================

@app.get(
    "/route",
    tags=["Navigation"],
)
def route_endpoint(
    start_latitude: float = Query(
        ...,
        description="Starting latitude",
    ),
    start_longitude: float = Query(
        ...,
        description="Starting longitude",
    ),
    destination_latitude: float = Query(
        ...,
        description="Destination latitude",
    ),
    destination_longitude: float = Query(
        ...,
        description="Destination longitude",
    ),
):
    """
    Calculate a route between the user and
    the selected hospital.

    Returns:

    - Distance
    - Duration
    - Navigation URL
    - Turn-by-turn directions
    """

    if get_route is None:

        raise HTTPException(
            status_code=500,
            detail=(
                "Route service is not available."
            ),
        )

    try:

        return get_route(
            start_latitude=start_latitude,
            start_longitude=start_longitude,
            destination_latitude=destination_latitude,
            destination_longitude=destination_longitude,
        )

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error),
        )


# ============================================================
# GET HOSPITAL BY ID
#
# KEEP THIS AFTER ALL STATIC / SPECIAL HOSPITAL ROUTES.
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
# HOSPITALS BY CITY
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