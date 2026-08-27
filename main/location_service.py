"""
WellNect - Location & Nearby Hospital Service

Provides:
    1. User location handling
    2. Real nearby hospital search using Google Places API
    3. Hospital distance calculation
    4. Real hospital website URLs
    5. Google Maps location URLs

The Google API key is read from the environment:
    GOOGLE_MAPS_API_KEY
"""

import math
import os
from typing import Optional

import requests
from sqlalchemy.orm import Session

from model import Hospital


# ============================================================
# CONFIGURATION
# ============================================================

GOOGLE_PLACES_URL = (
    "https://places.googleapis.com/v1/places:searchNearby"
)


# ============================================================
# BASIC LOCATION
# ============================================================

def get_location(
    latitude: float,
    longitude: float,
):
    """
    Return the supplied user coordinates.
    """

    return {
        "status": "success",
        "latitude": latitude,
        "longitude": longitude,
    }


# ============================================================
# DISTANCE CALCULATION
# ============================================================

def calculate_distance_km(
    latitude1: float,
    longitude1: float,
    latitude2: float,
    longitude2: float,
) -> float:
    """
    Calculate the distance between two coordinates
    using the Haversine formula.
    """

    earth_radius_km = 6371.0

    lat1 = math.radians(latitude1)
    lat2 = math.radians(latitude2)

    delta_lat = math.radians(
        latitude2 - latitude1
    )

    delta_lon = math.radians(
        longitude2 - longitude1
    )

    a = (
        math.sin(delta_lat / 2) ** 2
        + math.cos(lat1)
        * math.cos(lat2)
        * math.sin(delta_lon / 2) ** 2
    )

    c = 2 * math.atan2(
        math.sqrt(a),
        math.sqrt(1 - a),
    )

    return round(
        earth_radius_km * c,
        2,
    )


# ============================================================
# GOOGLE PLACES SEARCH
# ============================================================

def find_nearby_hospitals(
    db: Session,
    latitude: float,
    longitude: float,
    radius: float = 10.0,
    service: Optional[str] = None,
):
    """
    Find real hospitals near the supplied coordinates.

    Data comes from Google Places API.

    radius:
        kilometers
    """

    api_key = os.getenv(
        "GOOGLE_MAPS_API_KEY"
    )

    if not api_key:

        raise ValueError(
            "GOOGLE_MAPS_API_KEY is not configured."
        )

    # --------------------------------------------------------
    # Protect the API from excessively large searches
    # --------------------------------------------------------

    radius_km = max(
        0.5,
        min(radius, 50.0),
    )

    radius_meters = radius_km * 1000

    # --------------------------------------------------------
    # Google Places request
    # --------------------------------------------------------

    payload = {
        "includedTypes": [
            "hospital"
        ],
        "maxResultCount": 20,
        "locationRestriction": {
            "circle": {
                "center": {
                    "latitude": latitude,
                    "longitude": longitude,
                },
                "radius": radius_meters,
            }
        },
        "rankPreference": "DISTANCE",
    }

    headers = {
        "Content-Type": "application/json",
        "X-Goog-Api-Key": api_key,
        "X-Goog-FieldMask": (
            "places.id,"
            "places.displayName,"
            "places.formattedAddress,"
            "places.location,"
            "places.nationalPhoneNumber,"
            "places.internationalPhoneNumber,"
            "places.websiteUri,"
            "places.googleMapsUri,"
            "places.rating,"
            "places.userRatingCount,"
            "places.businessStatus,"
            "places.currentOpeningHours,"
            "places.primaryType"
        ),
    }

    try:

        response = requests.post(
            GOOGLE_PLACES_URL,
            json=payload,
            headers=headers,
            timeout=15,
        )

    except requests.RequestException as error:

        raise ValueError(
            f"Unable to connect to Google Places: {error}"
        )

    # --------------------------------------------------------
    # Google API error
    # --------------------------------------------------------

    if not response.ok:

        try:
            google_error = response.json()

        except Exception:
            google_error = response.text

        raise ValueError(
            "Google Places API request failed: "
            f"{google_error}"
        )

    try:
        data = response.json()

    except Exception as error:

        raise ValueError(
            f"Invalid response from Google Places: {error}"
        )

    places = data.get(
        "places",
        [],
    )

    hospitals = []

    # --------------------------------------------------------
    # Convert Google results into WellNect format
    # --------------------------------------------------------

    for place in places:

        location = place.get(
            "location",
            {},
        )

        hospital_latitude = location.get(
            "latitude"
        )

        hospital_longitude = location.get(
            "longitude"
        )

        if (
            hospital_latitude is None
            or hospital_longitude is None
        ):
            continue

        distance = calculate_distance_km(
            latitude,
            longitude,
            hospital_latitude,
            hospital_longitude,
        )

        display_name = place.get(
            "displayName",
            {},
        )

        hospital_name = display_name.get(
            "text",
            "Hospital",
        )

        website = place.get(
            "websiteUri"
        )

        maps_url = place.get(
            "googleMapsUri"
        )

        phone = (
            place.get(
                "internationalPhoneNumber"
            )
            or place.get(
                "nationalPhoneNumber"
            )
        )

        opening_hours = place.get(
            "currentOpeningHours",
            {},
        )

        hospitals.append(
            {
                "id": place.get("id"),
                "name": hospital_name,
                "address": place.get(
                    "formattedAddress"
                ),
                "latitude": hospital_latitude,
                "longitude": hospital_longitude,
                "phone": phone,
                "website": website,
                "google_maps_url": maps_url,
                "rating": place.get(
                    "rating"
                ),
                "user_rating_count": place.get(
                    "userRatingCount"
                ),
                "business_status": place.get(
                    "businessStatus"
                ),
                "primary_type": place.get(
                    "primaryType"
                ),
                "distance_km": distance,
                "open_now": opening_hours.get(
                    "openNow"
                ),
            }
        )

    # --------------------------------------------------------
    # Sort by nearest first
    # --------------------------------------------------------

    hospitals.sort(
        key=lambda hospital: hospital.get(
            "distance_km",
            float("inf"),
        )
    )

    return {
        "status": "success",
        "source": "Google Places",
        "user_location": {
            "latitude": latitude,
            "longitude": longitude,
        },
        "radius_km": radius_km,
        "service": service,
        "count": len(hospitals),
        "hospitals": hospitals,
    }


# ============================================================
# DATABASE HOSPITAL LOCATIONS
# ============================================================

def get_location_data(
    db: Session,
    latitude: float,
    longitude: float,
):
    """
    Return the user's coordinates and hospitals stored
    in the WellNect database.

    This preserves the existing database functionality.
    """

    hospitals = (
        db.query(Hospital)
        .order_by(Hospital.id)
        .all()
    )

    hospital_locations = []

    for hospital in hospitals:

        hospital_locations.append(
            {
                "id": hospital.id,
                "name": hospital.name,
                "city": hospital.city,
                "latitude": hospital.latitude,
                "longitude": hospital.longitude,
            }
        )

    return {
        "user_location": {
            "latitude": latitude,
            "longitude": longitude,
        },
        "hospitals": hospital_locations,
    }