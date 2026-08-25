"""
WellNect - Member 11 Test
Smart Hospital Ranking
"""

import os
import sys


# ------------------------------------------------------------
# Allow imports from the main folder
# ------------------------------------------------------------

CURRENT_DIR = os.path.dirname(
    os.path.abspath(__file__)
)

MAIN_DIR = os.path.abspath(
    os.path.join(CURRENT_DIR, "..", "main")
)

sys.path.insert(0, MAIN_DIR)


# ------------------------------------------------------------
# Imports
# ------------------------------------------------------------

from database import SessionLocal
from ranking_engine import rank_hospitals


# ------------------------------------------------------------
# Test configuration
# ------------------------------------------------------------

LATITUDE = 12.9716
LONGITUDE = 77.5946

RADIUS_KM = 10

SERVICES = [
    "MRI",
    "Emergency",
]


# ------------------------------------------------------------
# Test
# ------------------------------------------------------------

def test_smart_ranking():

    db = SessionLocal()

    try:

        print("=" * 70)
        print("WELLNECT - MEMBER 11 SMART RANKING TEST")
        print("=" * 70)

        print("\nUser location:")
        print(f"Latitude  : {LATITUDE}")
        print(f"Longitude : {LONGITUDE}")

        print("\nRadius:")
        print(f"{RADIUS_KM} km")

        print("\nRequested services:")

        for service in SERVICES:
            print(f" - {service}")

        print("\nRanking hospitals...")
        print("-" * 70)

        result = rank_hospitals(
            db=db,
            latitude=LATITUDE,
            longitude=LONGITUDE,
            radius_km=RADIUS_KM,
            services=SERVICES,
        )

        hospitals = result["hospitals"]

        # ----------------------------------------------------
        # Basic validation
        # ----------------------------------------------------

        assert isinstance(
            hospitals,
            list
        )

        # ----------------------------------------------------
        # Display results
        # ----------------------------------------------------

        print(
            f"\nRanked hospitals: {len(hospitals)}"
        )

        for hospital in hospitals:

            print("-" * 70)

            print(
                f"Rank     : {hospital['rank']}"
            )

            print(
                f"ID       : {hospital['id']}"
            )

            print(
                f"Name     : {hospital['name']}"
            )

            print(
                f"City     : {hospital['city']}"
            )

            print(
                f"Rating   : {hospital['rating']}"
            )

            print(
                f"Distance : "
                f"{hospital['distance_km']} km"
            )

            print(
                f"Service Match : "
                f"{hospital['service_match_percent']}%"
            )

            print(
                f"Final Score   : "
                f"{hospital['final_score']}"
            )

        # ----------------------------------------------------
        # Verify ranking order
        # ----------------------------------------------------

        scores = [
            hospital["final_score"]
            for hospital in hospitals
        ]

        assert scores == sorted(
            scores,
            reverse=True,
        )

        # ----------------------------------------------------
        # Verify rank numbers
        # ----------------------------------------------------

        for index, hospital in enumerate(
            hospitals,
            start=1,
        ):

            assert hospital["rank"] == index

        # ----------------------------------------------------
        # Verify every hospital is inside radius
        # ----------------------------------------------------

        for hospital in hospitals:

            assert (
                hospital["distance_km"]
                <= RADIUS_KM
            )

        # ----------------------------------------------------
        # Verify requested services
        # ----------------------------------------------------

        assert (
            result["requested_services"]
            == SERVICES
        )

        print("-" * 70)
        print("\n" + "=" * 70)
        print("SMART RANKING TEST PASSED")
        print("=" * 70)

    finally:

        db.close()


# ------------------------------------------------------------
# Run directly
# ------------------------------------------------------------

if __name__ == "__main__":

    try:

        test_smart_ranking()

    except Exception as error:

        print("\n" + "=" * 70)
        print("SMART RANKING TEST FAILED")
        print("=" * 70)

        print(f"Error: {error}")

        sys.exit(1)