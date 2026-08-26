"""
WellNect - Route & Navigation Service

Member 12:
    Generate a road route from the user's location
    to a selected hospital using a routing provider.
"""

import json
from urllib.request import Request, urlopen
from urllib.parse import quote


OSRM_URL = "https://router.project-osrm.org/route/v1/driving"


def get_route(
    user_latitude: float,
    user_longitude: float,
    hospital_latitude: float,
    hospital_longitude: float,
):
    """
    Generate a driving route from the user location
    to the selected hospital.

    Uses OSRM routing service.
    """

    # --------------------------------------------------------
    # Validate coordinates
    # --------------------------------------------------------

    if not -90 <= user_latitude <= 90:
        raise ValueError(
            "User latitude must be between -90 and 90."
        )

    if not -180 <= user_longitude <= 180:
        raise ValueError(
            "User longitude must be between -180 and 180."
        )

    if not -90 <= hospital_latitude <= 90:
        raise ValueError(
            "Hospital latitude must be between -90 and 90."
        )

    if not -180 <= hospital_longitude <= 180:
        raise ValueError(
            "Hospital longitude must be between -180 and 180."
        )

    # --------------------------------------------------------
    # OSRM expects:
    # longitude,latitude;longitude,latitude
    # --------------------------------------------------------

    coordinates = (
        f"{user_longitude},{user_latitude};"
        f"{hospital_longitude},{hospital_latitude}"
    )

    url = (
        f"{OSRM_URL}/{quote(coordinates)}"
        "?overview=false"
        "&steps=true"
    )

    request = Request(
        url,
        headers={
            "User-Agent": "WellNect/1.0"
        },
    )

    try:

        with urlopen(
            request,
            timeout=10,
        ) as response:

            data = json.loads(
                response.read().decode("utf-8")
            )

    except Exception as error:

        raise ValueError(
            f"Routing service unavailable: {error}"
        )

    # --------------------------------------------------------
    # Check routing response
    # --------------------------------------------------------

    if data.get("code") != "Ok":

        raise ValueError(
            "Unable to generate route."
        )

    routes = data.get("routes", [])

    if not routes:

        raise ValueError(
            "No route was found."
        )

    route = routes[0]

    # Distance returned by OSRM is metres
    distance_km = route["distance"] / 1000

    # Duration returned by OSRM is seconds
    duration_minutes = route["duration"] / 60

    # --------------------------------------------------------
    # Extract driving instructions
    # --------------------------------------------------------

    directions = []

    for leg in route.get("legs", []):

        for step in leg.get("steps", []):

            maneuver = step.get(
                "maneuver",
                {},
            )

            instruction = step.get(
                "name"
            )

            if instruction:

                directions.append(
                    {
                        "instruction": instruction,
                        "distance_km": round(
                            step["distance"] / 1000,
                            2,
                        ),
                        "type": maneuver.get(
                            "type"
                        ),
                        "modifier": maneuver.get(
                            "modifier"
                        ),
                    }
                )

    # --------------------------------------------------------
    # Navigation URL
    # --------------------------------------------------------

    navigation_url = (
        "https://www.google.com/maps/dir/"
        f"{user_latitude},{user_longitude}/"
        f"{hospital_latitude},{hospital_longitude}"
    )

    return {
        "route_available": True,
        "distance_km": round(
            distance_km,
            2,
        ),
        "duration_minutes": round(
            duration_minutes,
            1,
        ),
        "navigation_url": navigation_url,
        "directions": directions,
    }