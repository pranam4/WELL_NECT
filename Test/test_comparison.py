"""
WellNect - Hospital Comparison Test

Member 8:
    Hospital Comparison Engine
"""

import sys
from pathlib import Path

# Add main folder to Python path
MAIN_DIR = Path(__file__).resolve().parent.parent / "main"

sys.path.insert(0, str(MAIN_DIR))

from database import SessionLocal
from comparison_engine import compare_hospitals


print("=" * 70)
print("WELLNECT HOSPITAL COMPARISON TEST")
print("=" * 70)

db = SessionLocal()

try:

    # ========================================================
    # Hospitals to compare
    # ========================================================

    hospital_ids = [2, 3, 4]

    # ========================================================
    # Requested services
    # ========================================================

    services = [
        "MRI",
        "Emergency",
    ]

    print()
    print("Hospitals selected:")
    print("-------------------")

    for hospital_id in hospital_ids:
        print(f" - Hospital ID: {hospital_id}")

    print()
    print("Requested services:")
    print("-------------------")

    for service in services:
        print(f" - {service}")

    print()
    print("Comparing...")
    print("-" * 70)

    # ========================================================
    # Run comparison
    # ========================================================

    result = compare_hospitals(
        db=db,
        hospital_ids=hospital_ids,
        services=services,
    )

    # ========================================================
    # Display results
    # ========================================================

    print()
    print(
        f"Compared hospitals: {result['count']}"
    )

    print()

    for hospital in result["hospitals"]:

        comparison = hospital["comparison"]

        print(
            f"Rank   : {comparison['rank']}"
        )

        print(
            f"ID     : {hospital['id']}"
        )

        print(
            f"Name   : {hospital['name']}"
        )

        print(
            f"City   : {hospital['city']}"
        )

        print(
            f"Rating : {hospital['rating']}"
        )

        print(
            "Match  : "
            f"{comparison['service_match_percentage']}%"
        )

        print("Available services:")

        for service in comparison[
            "available_services"
        ]:
            print(f" - {service}")

        print("-" * 70)

    print()
    print("=" * 70)
    print("COMPARISON TEST COMPLETED")
    print("=" * 70)

except Exception as error:

    print()
    print("=" * 70)
    print("COMPARISON TEST FAILED")
    print("=" * 70)

    print(f"Error: {error}")

finally:

    db.close()