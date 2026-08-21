
from database import SessionLocal, create_tables
from model import Hospital
from service_model import Service


HOSPITALS = [
    {
        "name": "Apollo Hospitals",
        "address": "21 Greams Lane",
        "city": "Chennai",
        "latitude": 13.0569,
        "longitude": 80.2425,
        "contact": "+91-44-28290200",
        "rating": 4.6,
    },
    {
        "name": "Fortis Hospital",
        "address": "154/9 Bannerghatta Road",
        "city": "Bengaluru",
        "latitude": 12.8958,
        "longitude": 77.5986,
        "contact": "+91-80-66214444",
        "rating": 4.5,
    },
    {
        "name": "Max Super Speciality Hospital",
        "address": "Press Enclave Road, Saket",
        "city": "New Delhi",
        "latitude": 28.5271,
        "longitude": 77.2149,
        "contact": "+91-11-26515050",
        "rating": 4.4,
    },
    {
        "name": "Kokilaben Dhirubhai Ambani Hospital",
        "address": "Rao Saheb Achutrao Patwardhan Marg",
        "city": "Mumbai",
        "latitude": 19.1319,
        "longitude": 72.8258,
        "contact": "+91-22-30999999",
        "rating": 4.7,
    },
    {
        "name": "CARE Hospitals",
        "address": "Banjara Hills",
        "city": "Hyderabad",
        "latitude": 17.4156,
        "longitude": 78.4347,
        "contact": "+91-40-61656565",
        "rating": 4.3,
    },
]


SERVICES = [
    {
        "name": "Emergency",
        "description": "24/7 emergency medical care.",
        "category": "Emergency Care",
    },
    {
        "name": "ICU",
        "description": "Intensive care for critically ill patients.",
        "category": "Critical Care",
    },
    {
        "name": "MRI",
        "description": "Magnetic resonance imaging services.",
        "category": "Diagnostics",
    },
    {
        "name": "CT Scan",
        "description": "Computed tomography diagnostic imaging.",
        "category": "Diagnostics",
    },
    {
        "name": "Cardiology",
        "description": "Diagnosis and treatment of heart conditions.",
        "category": "Specialty",
    },
    {
        "name": "Orthopedics",
        "description": "Treatment of bones, joints and muscles.",
        "category": "Specialty",
    },
    {
        "name": "Blood Bank",
        "description": "Blood storage and transfusion services.",
        "category": "Support Services",
    },
    {
        "name": "Pharmacy",
        "description": "Hospital pharmacy and medication services.",
        "category": "Support Services",
    },
]


def seed_hospitals():
    inserted = 0

    with SessionLocal() as db:
        for data in HOSPITALS:
            exists = (
                db.query(Hospital)
                .filter(Hospital.name == data["name"])
                .first()
            )

            if exists:
                continue

            db.add(Hospital(**data))
            inserted += 1

        db.commit()

    return inserted


def seed_services():
    inserted = 0

    with SessionLocal() as db:
        for data in SERVICES:
            exists = (
                db.query(Service)
                .filter(Service.name == data["name"])
                .first()
            )

            if exists:
                continue

            db.add(Service(**data))
            inserted += 1

        db.commit()

    return inserted


def main():
    print("=" * 50)
    print("WELLNECT DATABASE SEED")
    print("=" * 50)

    print("Creating tables...")
    create_tables()

    print("Seeding hospitals...")
    hospitals = seed_hospitals()

    print("Seeding services...")
    services = seed_services()

    print(f"Hospitals inserted : {hospitals}")
    print(f"Services inserted  : {services}")
    print("Database setup completed successfully.")


if __name__ == "__main__":
    main()

