"""
WellNect - Member 9 Location Test

Tests:
    1. User latitude and longitude are accepted
    2. Hospital coordinates are returned
    3. Hospital location data comes from the database
"""

import sys
from pathlib import Path

# Add main folder to Python path
MAIN_DIR = Path(__file__).resolve().parent.parent / "main"
sys.path.insert(0, str(MAIN_DIR))

from database import SessionLocal
from location_service import get_location_data


def main():
    print("=" * 70)
    print("WELLNECT MEMBER 9 - LOCATION FOUNDATION TEST")
    print("=" * 70)

    # --------------------------------------------------------
    # Test user location
    # --------------------------------------------------------

    latitude = 12.9716
    longitude = 77.5946

    print("\nUser location:")
    print("-------------------")
    print(f"Latitude  : {latitude}")
    print(f"Longitude : {longitude}")

    # --------------------------------------------------------
    # Database connection
    # --------------------------------------------------------

    db = SessionLocal()

    try:

        print("\nFetching hospital coordinates...")
        print("-" * 70)

        result = get_location_data(
            db=db,
            latitude=latitude,
            longitude=longitude,
        )

        # ----------------------------------------------------
        # Validate user location
        # ----------------------------------------------------

        user_location = result["user_location"]

        assert user_location["latitude"] == latitude
        assert user_location["longitude"] == longitude

        # ----------------------------------------------------
        # Validate hospitals
        # ----------------------------------------------------

        hospitals = result["hospitals"]

        assert len(hospitals) > 0

        print(f"\nHospitals found: {len(hospitals)}")
        print("-" * 70)

        for hospital in hospitals:

            print(f"ID        : {hospital['id']}")
            print(f"Name      : {hospital['name']}")
            print(f"City      : {hospital['city']}")
            print(f"Latitude  : {hospital['latitude']}")
            print(f"Longitude : {hospital['longitude']}")
            print("-" * 70)

            # Make sure coordinates exist
            assert hospital["latitude"] is not None
            assert hospital["longitude"] is not None

        # ----------------------------------------------------
        # Final result
        # ----------------------------------------------------

        print("\n" + "=" * 70)
        print("LOCATION FOUNDATION TEST PASSED")
        print("=" * 70)

    except Exception as error:

        print("\n" + "=" * 70)
        print("LOCATION FOUNDATION TEST FAILED")
        print("=" * 70)
        print(f"Error: {error}")

        raise

    finally:
        db.close()


if __name__ == "__main__":
    main()