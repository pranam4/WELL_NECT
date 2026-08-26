"""
WellNect - Member 12 Test
Route & Navigation
"""

import os
import sys


# ------------------------------------------------------------
# Allow imports from main folder
# ------------------------------------------------------------

CURRENT_DIR = os.path.dirname(
    os.path.abspath(__file__)
)

MAIN_DIR = os.path.abspath(
    os.path.join(CURRENT_DIR, "..", "main")
)

sys.path.insert(0, MAIN_DIR)


# ------------------------------------------------------------
# Import
# ------------------------------------------------------------

from route_service import get_route


# ------------------------------------------------------------
# Test
# ------------------------------------------------------------

def test_route_service():

    print("=" * 70)
    print("WELLNECT - MEMBER 12 ROUTE TEST")
    print("=" * 70)

    user_latitude = 12.9716
    user_longitude = 77.5946

    hospital_latitude = 12.8958
    hospital_longitude = 77.597

    print("\nUser location:")
    print(f"Latitude  : {user_latitude}")
    print(f"Longitude : {user_longitude}")

    print("\nHospital location:")
    print(f"Latitude  : {hospital_latitude}")
    print(f"Longitude : {hospital_longitude}")

    print("\nGenerating route...")
    print("-" * 70)

    result = get_route(
        user_latitude=user_latitude,
        user_longitude=user_longitude,
        hospital_latitude=hospital_latitude,
        hospital_longitude=hospital_longitude,
    )

    # --------------------------------------------------------
    # Validate response
    # --------------------------------------------------------

    assert isinstance(result, dict)

    assert result["route_available"] is True

    assert result["distance_km"] > 0

    assert result["duration_minutes"] > 0

    assert result["navigation_url"]

    assert isinstance(
        result["directions"],
        list,
    )

    # --------------------------------------------------------
    # Display result
    # --------------------------------------------------------

    print(
        f"Distance  : "
        f"{result['distance_km']} km"
    )

    print(
        f"Duration  : "
        f"{result['duration_minutes']} minutes"
    )

    print(
        f"Navigation: "
        f"{result['navigation_url']}"
    )

    print(
        f"Directions: "
        f"{len(result['directions'])} steps"
    )

    print("-" * 70)

    print("\n" + "=" * 70)
    print("ROUTE SERVICE TEST PASSED")
    print("=" * 70)


# ------------------------------------------------------------
# Run directly
# ------------------------------------------------------------

if __name__ == "__main__":

    try:

        test_route_service()

    except Exception as error:

        print("\n" + "=" * 70)
        print("ROUTE SERVICE TEST FAILED")
        print("=" * 70)

        print(f"Error: {error}")

        sys.exit(1)