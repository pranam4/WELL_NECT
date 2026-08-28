"""
WellNect - FastAPI Application

Hospital Service Comparison and Navigation Platform

Backend modules:
    Member 1  - FastAPI foundation
    Member 2  - Hospital search
    Member 3  - Service availability
    Member 8  - Hospital comparison
    Member 9  - Location foundation
    Member 10 - Nearby hospital search
    Member 11 - Smart hospital ranking
    Member 12 - Route / navigation
    Member 13 - Frontend integration

Authentication:
    Frontend demo login only.
"""

from fastapi import (
    Depends,
    FastAPI,
    HTTPException,
    Query,
)

from fastapi.middleware.cors import CORSMiddleware

from sqlalchemy import text
from sqlalchemy.orm import Session

from database import get_db
from model import Hospital


# ============================================================
# MEMBER 2 - HOSPITAL SEARCH
# ============================================================

from hospital_search import search_hospitals


# ============================================================
# MEMBER 3 - SERVICE AVAILABILITY
# ============================================================

from availability_search import (
    find_hospitals_by_services,
)


# ============================================================
# MEMBER 8 - HOSPITAL COMPARISON
# ============================================================

from comparison_engine import (
    compare_hospitals,
)


# ============================================================
# MEMBER 9 / 10 - LOCATION + NEARBY HOSPITALS
# ============================================================

try:

    from location_service import (
        get_location,
        find_nearby_hospitals,
    )

except ImportError:

    get_location = None
    find_nearby_hospitals = None


# ============================================================
# MEMBER 11 - SMART RANKING
# ============================================================

try:

    from ranking_service import (
        rank_hospitals,
    )

except ImportError:

    rank_hospitals = None


# ============================================================
# MEMBER 12 - ROUTE / NAVIGATION
# ============================================================

try:

    from route_service import (
        get_route,
    )

except ImportError:

    get_route = None


# ============================================================
# FASTAPI APPLICATION
# ============================================================

app = FastAPI(
    title="WellNect API",
    description=(
        "Hospital Service Comparison "
        "and Navigation Platform"
    ),
    version="1.0.0",
)


# ============================================================
# CORS - FRONTEND CONNECTION
# ============================================================

app.add_middleware(
    CORSMiddleware,

    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],

    allow_credentials=True,

    allow_methods=["*"],

    allow_headers=["*"],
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
        "version": "1.0.0",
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
            "Hospital Service Comparison "
            "and Navigation"
        ),
        "authentication": (
            "Frontend demo login only"
        ),
    }


# ============================================================
# DATABASE HEALTH
# ============================================================

@app.get(
    "/health/database",
    tags=["Database"],
)
def database_health(
    db: Session = Depends(get_db),
):

    try:

        db.execute(
            text("SELECT 1")
        )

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


# ============================================================
# DATABASE STATUS
# ============================================================

@app.get(
    "/database/status",
    tags=["Database"],
)
def database_status(
    db: Session = Depends(get_db),
):

    try:

        db.execute(
            text("SELECT 1")
        )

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
# GET ALL HOSPITALS
# ============================================================

@app.get(
    "/hospitals",
    tags=["Hospitals"],
)
def get_hospitals(
    db: Session = Depends(get_db),
):

    hospitals = (
        db.query(Hospital)
        .order_by(Hospital.id)
        .all()
    )

    return hospitals


# ============================================================
# HOSPITAL SEARCH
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
    Search hospitals by:

    - Name
    - City
    - Address
    - Contact
    """

    return search_hospitals(
        db=db,
        search=search,
        city=city,
    )


# ============================================================
# SERVICE AVAILABILITY
# ============================================================

@app.get(
    "/availability/search",
    tags=["Availability"],
)
def search_availability_endpoint(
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
    Find hospitals where ALL requested
    services are available.
    """

    return find_hospitals_by_services(
        db=db,
        services=services,
    )


# ============================================================
# HOSPITAL COMPARISON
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
            "Optional medical services."
        ),
    ),
    db: Session = Depends(get_db),
):

    """
    Compare hospitals using:

    - Hospital information
    - Rating
    - Requested service availability
    - Service match percentage
    - Comparison ranking
    """

    if len(ids) < 2:

        raise HTTPException(
            status_code=400,
            detail=(
                "At least 2 hospitals "
                "are required for comparison."
            ),
        )

    if len(ids) > 4:

        raise HTTPException(
            status_code=400,
            detail=(
                "A maximum of 4 hospitals "
                "can be compared."
            ),
        )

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
# LOCATION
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
    Return the user's location.
    """

    if not -90 <= latitude <= 90:

        raise HTTPException(
            status_code=400,
            detail="Invalid latitude.",
        )

    if not -180 <= longitude <= 180:

        raise HTTPException(
            status_code=400,
            detail="Invalid longitude.",
        )

    if get_location is not None:

        try:

            return get_location(
                latitude=latitude,
                longitude=longitude,
            )

        except TypeError:

            return get_location(
                latitude,
                longitude,
            )

    return {
        "status": "success",
        "latitude": latitude,
        "longitude": longitude,
    }


# ============================================================
# NEARBY HOSPITALS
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
        le=50,
        description=(
            "Search radius in kilometers."
        ),
    ),
    service: str | None = Query(
        None,
        description=(
            "Optional medical service."
        ),
    ),
    db: Session = Depends(get_db),
):

    """
    Find real nearby hospitals.

    The location_service module is responsible
    for retrieving nearby hospital information.
    """

    # Validate latitude

    if not -90 <= latitude <= 90:

        raise HTTPException(
            status_code=400,
            detail="Invalid latitude.",
        )

    # Validate longitude

    if not -180 <= longitude <= 180:

        raise HTTPException(
            status_code=400,
            detail="Invalid longitude.",
        )

    # Validate radius

    if radius <= 0 or radius > 50:

        raise HTTPException(
            status_code=400,
            detail=(
                "Radius must be greater than 0 "
                "and less than or equal to 50 km."
            ),
        )

    if find_nearby_hospitals is None:

        raise HTTPException(
            status_code=500,
            detail=(
                "Nearby hospital service is "
                "not available. Check "
                "location_service.py."
            ),
        )

    try:

        result = find_nearby_hospitals(
            db=db,
            latitude=latitude,
            longitude=longitude,
            radius=radius,
            service=service,
        )

        return result

    except TypeError:

        # Backward compatibility if the function
        # does not yet support "service".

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

        except Exception as error:

            raise HTTPException(
                status_code=500,
                detail=(
                    "Nearby hospital search failed: "
                    f"{str(error)}"
                ),
            )

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error),
        )

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=(
                "Nearby hospital search failed: "
                f"{str(error)}"
            ),
        )


# ============================================================
# SMART HOSPITAL RANKING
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
        le=50,
        description=(
            "Maximum distance in kilometers."
        ),
    ),
    db: Session = Depends(get_db),
):

    """
    Return hospitals ranked by the
    WellNect ranking engine.
    """

    if rank_hospitals is None:

        raise HTTPException(
            status_code=500,
            detail=(
                "Hospital ranking service "
                "is not available. Check "
                "ranking_service.py."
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

    except TypeError:

        try:

            return rank_hospitals(
                db=db,
                latitude=latitude,
                longitude=longitude,
                services=services,
            )

        except ValueError as error:

            raise HTTPException(
                status_code=400,
                detail=str(error),
            )

        except Exception as error:

            raise HTTPException(
                status_code=500,
                detail=(
                    "Hospital ranking failed: "
                    f"{str(error)}"
                ),
            )

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error),
        )

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=(
                "Hospital ranking failed: "
                f"{str(error)}"
            ),
        )


# ============================================================
# ROUTE / NAVIGATION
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
    Calculate route from user to hospital.
    """

    # Validate starting coordinates

    if not -90 <= start_latitude <= 90:

        raise HTTPException(
            status_code=400,
            detail="Invalid starting latitude.",
        )

    if not -180 <= start_longitude <= 180:

        raise HTTPException(
            status_code=400,
            detail="Invalid starting longitude.",
        )

    # Validate destination coordinates

    if not -90 <= destination_latitude <= 90:

        raise HTTPException(
            status_code=400,
            detail="Invalid destination latitude.",
        )

    if not -180 <= destination_longitude <= 180:

        raise HTTPException(
            status_code=400,
            detail="Invalid destination longitude.",
        )

    if get_route is None:

        raise HTTPException(
            status_code=500,
            detail=(
                "Route service is not available. "
                "Check route_service.py."
            ),
        )

    try:

        return get_route(
            start_latitude=start_latitude,
            start_longitude=start_longitude,
            destination_latitude=destination_latitude,
            destination_longitude=destination_longitude,
        )

    except TypeError:

        try:

            return get_route(
                start_latitude,
                start_longitude,
                destination_latitude,
                destination_longitude,
            )

        except ValueError as error:

            raise HTTPException(
                status_code=400,
                detail=str(error),
            )

        except Exception as error:

            raise HTTPException(
                status_code=500,
                detail=(
                    "Route calculation failed: "
                    f"{str(error)}"
                ),
            )

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error),
        )

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=(
                "Route calculation failed: "
                f"{str(error)}"
            ),
        )


# ============================================================
# GET HOSPITAL BY ID
# ============================================================

@app.get(
    "/hospitals/{hospital_id}",
    tags=["Hospitals"],
)
def get_hospital(
    hospital_id: int,
    db: Session = Depends(get_db),
):

    hospital = (
        db.query(Hospital)
        .filter(
            Hospital.id == hospital_id
        )
        .first()
    )

    if hospital is None:

        raise HTTPException(
            status_code=404,
            detail=(
                f"Hospital {hospital_id} "
                "was not found."
            ),
        )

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

    hospitals = (
        db.query(Hospital)
        .filter(
            Hospital.city.ilike(city)
        )
        .order_by(
            Hospital.rating.desc()
        )
        .all()
    )

    return hospitals