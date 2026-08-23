from database import SessionLocal
from availability_search import find_hospitals_by_services


def main():

    with SessionLocal() as db:

        print("=" * 70)
        print("WELLNECT SERVICE AVAILABILITY TEST")
        print("=" * 70)

        services = [
            "MRI",
            "Emergency",
        ]

        print()
        print("Requested services:")
        print(" - MRI")
        print(" - Emergency")

        print()
        print("Searching...")
        print("-" * 70)

        hospitals = find_hospitals_by_services(
            db,
            services,
        )

        print()

        if not hospitals:

            print(
                "No hospitals found "
                "with all requested services available."
            )

        else:

            print(
                f"Matching hospitals: {len(hospitals)}"
            )

            print()

            for hospital in hospitals:

                print(f"ID     : {hospital.id}")
                print(f"Name   : {hospital.name}")
                print(f"City   : {hospital.city}")
                print(f"Rating : {hospital.rating}")

                print("-" * 70)


if __name__ == "__main__":
    main()