"""
WellNect - Member 10 Test

Tests nearby hospital search using
user coordinates and selected radius.
"""

import sys
import os


# ============================================================
# Add main folder to Python path
# ============================================================

MAIN_DIR = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "..",
        "main",
    )
)

sys.path.insert(0, MAIN_DIR)


from database import SessionLocal
from nearby_hospitals import find_nearby_hospitals


def main():

    print("=" * 70)
    print("WELLNECT NEARBY HOSPITAL TEST")
    print("=" * 70)

    # Example user location
    latitude = 12.9716
    longitude = 77.5946

    # User-selected radius
    radius_km = 10

    print("\nUser location:")
    print(f"Latitude  : {latitude}")
    print(f"Longitude : {longitude}")
    print(f"Radius    : {radius_km} km")

    print("\nSearching nearby hospitals...")
    print("-" * 70)

    db = SessionLocal()

    try:

        result = find_nearby_hospitals(
            db=db,
            latitude=latitude,
            longitude=longitude,
            radius_km=radius_km,
        )

        hospitals = result["hospitals"]

        print(
            f"\nNearby hospitals: {len(hospitals)}"
        )

        print("-" * 70)

        for hospital in hospitals:

            print(
                f"ID        : {hospital['id']}"
            )

            print(
                f"Name      : {hospital['name']}"
            )

            print(
                f"City      : {hospital['city']}"
            )

            print(
                f"Latitude  : {hospital['latitude']}"
            )

            print(
                f"Longitude : {hospital['longitude']}"
            )

            print(
                f"Rating    : {hospital['rating']}"
            )

            print(
                f"Distance  : "
                f"{hospital['distance_km']} km"
            )

            print("-" * 70)

        print("\n" + "=" * 70)
        print("NEARBY HOSPITAL TEST PASSED")
        print("=" * 70)

    except Exception as error:

        print("\n" + "=" * 70)
        print("NEARBY HOSPITAL TEST FAILED")
        print("=" * 70)

        print(f"Error: {error}")

    finally:

        db.close()


if __name__ == "__main__":
    main()