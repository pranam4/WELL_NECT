"""
WellNect - Location & Nearby Hospital Service

Provides:
    1. User location handling
    2. Real nearby hospital search using Google Places API
    3. Hospital distance calculation
    4. Real hospital website URLs
    5. Google Maps location URLs
    6. Hospital-quality filtering

Google API key:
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
    Calculate distance between two coordinates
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
# TEXT NORMALIZATION
# ============================================================

def normalize_text(value: Optional[str]) -> str:
    """
    Normalize text for reliable filtering.
    """

    if not value:
        return ""

    return " ".join(
        value.lower().strip().split()
    )


# ============================================================
# HOSPITAL FILTERING
# ============================================================

def is_valid_hospital(place: dict) -> bool:
    """
    Decide whether a Google Places result is suitable
    for WellNect's hospital list.

    We intentionally remove businesses that are clearly
    clinics, pharmacies, dental centers, eye clinics,
    Ayurveda centers, diagnostic labs, etc.
    """

    primary_type = normalize_text(
        place.get("primaryType")
    )

    display_name = (
        place.get("displayName") or {}
    )

    name = normalize_text(
        display_name.get("text")
    )

    address = normalize_text(
        place.get("formattedAddress")
    )

    combined_text = (
        f"{name} {address}"
    )

    # --------------------------------------------------------
    # Google primary type must indicate hospital
    # --------------------------------------------------------

    if primary_type not in {
        "hospital",
        "medical_center",
    }:

        return False

    # --------------------------------------------------------
    # Clearly non-hospital businesses
    # --------------------------------------------------------

    excluded_words = [
        "pharmacy",
        "medical shop",
        "medical store",
        "chemist",
        "drug store",
        "dental",
        "dentist",
        "dental clinic",
        "eye clinic",
        "eye care",
        "optical",
        "opticals",
        "optician",
        "ayurveda",
        "ayurvedic clinic",
        "homeopathy",
        "homeopathic clinic",
        "physiotherapy",
        "physio clinic",
        "chiropractic",
        "chiropractor",
        "dermatology clinic",
        "skin clinic",
        "beauty clinic",
        "wellness center",
        "wellness centre",
        "diagnostic center",
        "diagnostic centre",
        "diagnostic lab",
        "laboratory",
        "pathology lab",
        "pathology laboratory",
        "fertility clinic",
        "pain clinic",
        "piles clinic",
        "fissure clinic",
        "fistula clinic",
        "doctor clinic",
        "specialist clinic",
        "polyclinic",
        "individual practice",
        "home care",
        "physician clinic",
    ]

    for word in excluded_words:

        if word in combined_text:

            return False

    return True


# ============================================================
# SERVICE RELEVANCE
# ============================================================

def service_is_relevant(
    place: dict,
    service: Optional[str],
) -> bool:
    """
    Determine whether a hospital is reasonably relevant
    to the requested medical service.

    IMPORTANT:
        We do not claim that a hospital definitely offers
        a service merely because it is nearby.

    For common hospital-wide services such as Cardiology,
    Neurology, Orthopedics, etc., a general/multispeciality
    hospital is considered a reasonable result.

    This function is intentionally conservative.
    """

    if not service:

        return True

    service_text = normalize_text(service)

    display_name = (
        place.get("displayName") or {}
    )

    name = normalize_text(
        display_name.get("text")
    )

    address = normalize_text(
        place.get("formattedAddress")
    )

    searchable_text = (
        f"{name} {address}"
    )

    # --------------------------------------------------------
    # Generic hospital services
    #
    # Nearby hospitals are reasonable candidates.
    # The frontend must NOT label them as confirmed service
    # providers unless the backend/database confirms it.
    # --------------------------------------------------------

    broad_services = {
        "cardiology",
        "neurology",
        "orthopedics",
        "orthopaedics",
        "general medicine",
        "emergency care",
        "critical care",
        "oncology",
        "pediatrics",
        "paediatrics",
        "gynecology",
        "gynaecology",
        "radiology",
        "general surgery",
        "pulmonology",
        "nephrology",
        "infectious disease",
    }

    if service_text in broad_services:

        return True

    # --------------------------------------------------------
    # Direct keyword matching for specific services
    # --------------------------------------------------------

    service_keywords = {
        "mri": [
            "mri",
            "magnetic resonance",
        ],

        "ct scan": [
            "ct",
            "ct scan",
            "computed tomography",
        ],

        "ct": [
            "ct",
            "ct scan",
            "computed tomography",
        ],

        "dentistry": [
            "dental",
            "dentist",
        ],

        "ent": [
            "ent",
            "ear nose throat",
            "otorhinolaryngology",
        ],

        "dermatology": [
            "dermatology",
            "skin",
        ],

        "ophthalmology": [
            "ophthalmology",
            "eye",
            "vision",
        ],

        "pathology": [
            "pathology",
            "laboratory",
            "diagnostic",
        ],
    }

    keywords = service_keywords.get(
        service_text
    )

    if not keywords:

        return True

    return any(
        keyword in searchable_text
        for keyword in keywords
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
    Find real nearby hospitals using Google Places API.

    Results are filtered so obvious clinics, pharmacies,
    dental centers, eye clinics, Ayurveda centers, etc.
    are not presented as hospitals.
    """

    # --------------------------------------------------------
    # API KEY
    # --------------------------------------------------------

    api_key = os.getenv(
        "GOOGLE_MAPS_API_KEY"
    )

    if not api_key:

        raise ValueError(
            "GOOGLE_MAPS_API_KEY is not configured."
        )

    # --------------------------------------------------------
    # Validate coordinates
    # --------------------------------------------------------

    if not -90 <= latitude <= 90:

        raise ValueError(
            "Invalid latitude."
        )

    if not -180 <= longitude <= 180:

        raise ValueError(
            "Invalid longitude."
        )

    # --------------------------------------------------------
    # Radius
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
            "places.primaryType,"
            "places.types"
        ),
    }

    # --------------------------------------------------------
    # Request
    # --------------------------------------------------------

    try:

        response = requests.post(
            GOOGLE_PLACES_URL,
            json=payload,
            headers=headers,
            timeout=15,
        )

    except requests.RequestException as error:

        raise ValueError(
            "Unable to connect to Google Places: "
            f"{error}"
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

    # --------------------------------------------------------
    # Parse JSON
    # --------------------------------------------------------

    try:

        data = response.json()

    except Exception as error:

        raise ValueError(
            "Invalid response from Google Places: "
            f"{error}"
        )

    places = data.get(
        "places",
        [],
    )

    hospitals = []

    # ========================================================
    # PROCESS RESULTS
    # ========================================================

    for place in places:

        # ----------------------------------------------------
        # Hospital filtering
        # ----------------------------------------------------

        if not is_valid_hospital(place):

            continue

        # ----------------------------------------------------
        # Service relevance
        # ----------------------------------------------------

        if not service_is_relevant(
            place,
            service,
        ):

            continue

        # ----------------------------------------------------
        # Coordinates
        # ----------------------------------------------------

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

        # ----------------------------------------------------
        # Distance
        # ----------------------------------------------------

        distance = calculate_distance_km(
            latitude,
            longitude,
            hospital_latitude,
            hospital_longitude,
        )

        # ----------------------------------------------------
        # Name
        # ----------------------------------------------------

        display_name = (
            place.get("displayName")
            or {}
        )

        hospital_name = (
            display_name.get("text")
            or "Hospital"
        )

        # ----------------------------------------------------
        # Contact
        # ----------------------------------------------------

        phone = (
            place.get(
                "internationalPhoneNumber"
            )
            or place.get(
                "nationalPhoneNumber"
            )
        )

        # ----------------------------------------------------
        # Website
        # ----------------------------------------------------

        website = place.get(
            "websiteUri"
        )

        # ----------------------------------------------------
        # Google Maps
        # ----------------------------------------------------

        maps_url = place.get(
            "googleMapsUri"
        )

        # ----------------------------------------------------
        # Opening hours
        # ----------------------------------------------------

        opening_hours = (
            place.get(
                "currentOpeningHours"
            )
            or {}
        )

        # ----------------------------------------------------
        # Types
        # ----------------------------------------------------

        place_types = place.get(
            "types",
            [],
        )

        # ----------------------------------------------------
        # IMPORTANT:
        #
        # We do NOT automatically say:
        #
        # "✓ Cardiology"
        #
        # because Google returned a hospital.
        #
        # Instead, we expose the requested service as
        # "requested_service" and mark it as unverified.
        #
        # Your database/service availability system can
        # later confirm the actual service.
        # ----------------------------------------------------

        hospitals.append(
            {
                "id": place.get("id"),

                "name": hospital_name,

                "address": place.get(
                    "formattedAddress"
                ),

                "latitude": (
                    hospital_latitude
                ),

                "longitude": (
                    hospital_longitude
                ),

                "phone": phone,

                "website": website,

                "google_maps_url": maps_url,

                "rating": place.get(
                    "rating"
                ),

                "user_rating_count": (
                    place.get(
                        "userRatingCount"
                    )
                ),

                "business_status": (
                    place.get(
                        "businessStatus"
                    )
                ),

                "primary_type": (
                    place.get(
                        "primaryType"
                    )
                ),

                "types": place_types,

                "distance_km": distance,

                "open_now": (
                    opening_hours.get(
                        "openNow"
                    )
                ),

                "requested_service": service,

                "service_verified": False,
            }
        )

    # ========================================================
    # SORT
    # ========================================================

    hospitals.sort(
        key=lambda hospital: (
            hospital.get(
                "distance_km",
                float("inf"),
            ),

            -(
                hospital.get(
                    "rating"
                )
                or 0
            ),
        )
    )

    # ========================================================
    # RETURN
    # ========================================================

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