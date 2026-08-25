"""
WellNect - Smart Hospital Ranking

Member 11:
    Rank suitable hospitals using:
    1. Service suitability
    2. Distance
    3. Hospital rating
    4. Availability
"""

from sqlalchemy.orm import Session

from availability_search import find_hospitals_by_services
from nearby_hospitals import calculate_distance


def rank_hospitals(
    db: Session,
    latitude: float,
    longitude: float,
    radius_km: float,
    services: list[str],
):
    """
    Find suitable hospitals and rank them.

    Hospitals must first satisfy all requested services.
    Only then are distance and ranking calculated.
    """

    if not services:
        raise ValueError(
            "At least one service is required."
        )

    if radius_km <= 0:
        raise ValueError(
            "Radius must be greater than 0."
        )

    # --------------------------------------------------------
    # Step 1 - Service availability comes first
    # --------------------------------------------------------

    suitable_hospitals = find_hospitals_by_services(
        db=db,
        services=services,
    )

    ranked_hospitals = []

    # --------------------------------------------------------
    # Step 2 - Calculate distance only for suitable hospitals
    # --------------------------------------------------------

    for hospital in suitable_hospitals:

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

        # Ignore hospitals outside selected radius
        if distance > radius_km:
            continue

        # ----------------------------------------------------
        # Service suitability
        # All requested services are already Available.
        # Therefore service match = 100%.
        # ----------------------------------------------------

        service_match = 100.0

        # ----------------------------------------------------
        # Distance score
        #
        # 100 = very close
        # 0   = at the edge of radius
        # ----------------------------------------------------

        distance_score = max(
            0.0,
            100.0
            * (1 - (distance / radius_km)),
        )

        # ----------------------------------------------------
        # Rating score
        #
        # Hospital rating is assumed to be out of 5.
        # ----------------------------------------------------

        rating = hospital.rating or 0.0

        rating_score = min(
            100.0,
            (rating / 5.0) * 100.0,
        )

        # ----------------------------------------------------
        # Availability score
        #
        # All requested services are Available.
        # ----------------------------------------------------

        availability_score = 100.0

        # ----------------------------------------------------
        # Final ranking score
        #
        # Service suitability = highest priority
        # Distance             = second
        # Rating               = third
        # Availability         = fourth
        # ----------------------------------------------------

        final_score = (
            service_match * 0.50
            + distance_score * 0.25
            + rating_score * 0.15
            + availability_score * 0.10
        )

        ranked_hospitals.append(
            {
                "id": hospital.id,
                "name": hospital.name,
                "city": hospital.city,
                "address": hospital.address,
                "latitude": hospital.latitude,
                "longitude": hospital.longitude,
                "rating": rating,
                "distance_km": round(
                    distance,
                    2,
                ),
                "service_match_percent": service_match,
                "availability_score": availability_score,
                "distance_score": round(
                    distance_score,
                    2,
                ),
                "rating_score": round(
                    rating_score,
                    2,
                ),
                "final_score": round(
                    final_score,
                    2,
                ),
                "reason": (
                    "All requested services are "
                    "Available; ranked using "
                    "service suitability, distance "
                    "and hospital rating."
                ),
            }
        )

    # --------------------------------------------------------
    # Step 3 - Highest score first
    # --------------------------------------------------------

    ranked_hospitals.sort(
        key=lambda hospital: (
            -hospital["final_score"],
            hospital["distance_km"],
            -hospital["rating"],
        )
    )

    # --------------------------------------------------------
    # Step 4 - Add ranking position
    # --------------------------------------------------------

    for index, hospital in enumerate(
        ranked_hospitals,
        start=1,
    ):
        hospital["rank"] = index

    return {
        "user_location": {
            "latitude": latitude,
            "longitude": longitude,
        },
        "radius_km": radius_km,
        "requested_services": services,
        "hospitals": ranked_hospitals,
    }