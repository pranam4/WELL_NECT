"""
WellNect - Nearby Hospital Logic

Member 10:
    Find hospitals within a user-selected radius.
"""

from math import radians, sin, cos, sqrt, atan2

from sqlalchemy.orm import Session

from model import Hospital


EARTH_RADIUS_KM = 6371.0


def calculate_distance(
    latitude1: float,
    longitude1: float,
    latitude2: float,
    longitude2: float,
) -> float:
    """Calculate distance between two coordinates in kilometres."""

    lat1 = radians(latitude1)
    lon1 = radians(longitude1)

    lat2 = radians(latitude2)
    lon2 = radians(longitude2)

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = (
        sin(dlat / 2) ** 2
        + cos(lat1)
        * cos(lat2)
        * sin(dlon / 2) ** 2
    )

    c = 2 * atan2(
        sqrt(a),
        sqrt(1 - a),
    )

    return EARTH_RADIUS_KM * c


def find_nearby_hospitals(
    db: Session,
    latitude: float,
    longitude: float,
    radius_km: float,
):
    """Return hospitals within the selected radius."""

    if radius_km <= 0:
        raise ValueError(
            "Radius must be greater than 0."
        )

    hospitals = (
        db.query(Hospital)
        .all()
    )

    result = []

    for hospital in hospitals:

        if (
            hospital.latitude is None
            or hospital.longitude is None
        ):
            continue

        distance = calculate_distance(
            latitude,
            longitude,
            hospital.latitude,
            hospital.longitude,
        )

        if distance <= radius_km:

            result.append(
                {
                    "id": hospital.id,
                    "name": hospital.name,
                    "city": hospital.city,
                    "address": hospital.address,
                    "latitude": hospital.latitude,
                    "longitude": hospital.longitude,
                    "rating": hospital.rating,
                    "distance_km": round(
                        distance,
                        2,
                    ),
                }
            )

    # Nearest hospital first
    result.sort(
        key=lambda hospital: hospital["distance_km"]
    )

    return {
        "user_location": {
            "latitude": latitude,
            "longitude": longitude,
        },
        "radius_km": radius_km,
        "hospitals": result,
    }