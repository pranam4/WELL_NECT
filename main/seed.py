"""
WellNect - Database Seed Script

Purpose:
    Initialize and populate the WellNect PostgreSQL database
    with demo hospital, medical service, and service availability data.

Current Scope:
    Member 1 - Hospital Data
    Member 2 - Service Catalog
    Member 3 - Hospital-Service Availability Mapping

Note:
    Availability values are demo/project data and do not represent
    real-time hospital availability.
"""

from database import SessionLocal, create_tables
from model import Hospital
from service_model import Service
from availability_model import HospitalServiceAvailability


# ============================================================
# Availability Status Constants
# ============================================================

STATUS_AVAILABLE = "Available"
STATUS_LIMITED = "Limited"
STATUS_UNAVAILABLE = "Unavailable"
STATUS_UNKNOWN = "Unknown"

VALID_AVAILABILITY_STATUSES = {
    STATUS_AVAILABLE,
    STATUS_LIMITED,
    STATUS_UNAVAILABLE,
    STATUS_UNKNOWN,
}


# ============================================================
# Hospital Seed Data
# Member 1
# ============================================================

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


# ============================================================
# Medical Service Catalog
# Member 2
# ============================================================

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


# ============================================================
# Hospital-Service Availability
# Member 3
#
# Demo/project data only.
# ============================================================

AVAILABILITY_MAPPINGS = [
    # --------------------------------------------------------
    # Apollo Hospitals
    # --------------------------------------------------------

    {
        "hospital": "Apollo Hospitals",
        "service": "Emergency",
        "status": STATUS_AVAILABLE,
    },
    {
        "hospital": "Apollo Hospitals",
        "service": "ICU",
        "status": STATUS_AVAILABLE,
    },
    {
        "hospital": "Apollo Hospitals",
        "service": "MRI",
        "status": STATUS_LIMITED,
    },
    {
        "hospital": "Apollo Hospitals",
        "service": "CT Scan",
        "status": STATUS_AVAILABLE,
    },
    {
        "hospital": "Apollo Hospitals",
        "service": "Cardiology",
        "status": STATUS_AVAILABLE,
    },
    {
        "hospital": "Apollo Hospitals",
        "service": "Orthopedics",
        "status": STATUS_AVAILABLE,
    },
    {
        "hospital": "Apollo Hospitals",
        "service": "Blood Bank",
        "status": STATUS_AVAILABLE,
    },
    {
        "hospital": "Apollo Hospitals",
        "service": "Pharmacy",
        "status": STATUS_AVAILABLE,
    },

    # --------------------------------------------------------
    # Fortis Hospital
    # --------------------------------------------------------

    {
        "hospital": "Fortis Hospital",
        "service": "Emergency",
        "status": STATUS_AVAILABLE,
    },
    {
        "hospital": "Fortis Hospital",
        "service": "ICU",
        "status": STATUS_AVAILABLE,
    },
    {
        "hospital": "Fortis Hospital",
        "service": "MRI",
        "status": STATUS_AVAILABLE,
    },
    {
        "hospital": "Fortis Hospital",
        "service": "CT Scan",
        "status": STATUS_LIMITED,
    },
    {
        "hospital": "Fortis Hospital",
        "service": "Cardiology",
        "status": STATUS_AVAILABLE,
    },
    {
        "hospital": "Fortis Hospital",
        "service": "Orthopedics",
        "status": STATUS_AVAILABLE,
    },
    {
        "hospital": "Fortis Hospital",
        "service": "Blood Bank",
        "status": STATUS_LIMITED,
    },
    {
        "hospital": "Fortis Hospital",
        "service": "Pharmacy",
        "status": STATUS_AVAILABLE,
    },

    # --------------------------------------------------------
    # Max Super Speciality Hospital
    # --------------------------------------------------------

    {
        "hospital": "Max Super Speciality Hospital",
        "service": "Emergency",
        "status": STATUS_AVAILABLE,
    },
    {
        "hospital": "Max Super Speciality Hospital",
        "service": "ICU",
        "status": STATUS_AVAILABLE,
    },
    {
        "hospital": "Max Super Speciality Hospital",
        "service": "MRI",
        "status": STATUS_AVAILABLE,
    },
    {
        "hospital": "Max Super Speciality Hospital",
        "service": "CT Scan",
        "status": STATUS_AVAILABLE,
    },
    {
        "hospital": "Max Super Speciality Hospital",
        "service": "Cardiology",
        "status": STATUS_AVAILABLE,
    },
    {
        "hospital": "Max Super Speciality Hospital",
        "service": "Orthopedics",
        "status": STATUS_LIMITED,
    },
    {
        "hospital": "Max Super Speciality Hospital",
        "service": "Blood Bank",
        "status": STATUS_AVAILABLE,
    },
    {
        "hospital": "Max Super Speciality Hospital",
        "service": "Pharmacy",
        "status": STATUS_AVAILABLE,
    },

    # --------------------------------------------------------
    # Kokilaben Dhirubhai Ambani Hospital
    # --------------------------------------------------------

    {
        "hospital": "Kokilaben Dhirubhai Ambani Hospital",
        "service": "Emergency",
        "status": STATUS_AVAILABLE,
    },
    {
        "hospital": "Kokilaben Dhirubhai Ambani Hospital",
        "service": "ICU",
        "status": STATUS_AVAILABLE,
    },
    {
        "hospital": "Kokilaben Dhirubhai Ambani Hospital",
        "service": "MRI",
        "status": STATUS_AVAILABLE,
    },
    {
        "hospital": "Kokilaben Dhirubhai Ambani Hospital",
        "service": "CT Scan",
        "status": STATUS_AVAILABLE,
    },
    {
        "hospital": "Kokilaben Dhirubhai Ambani Hospital",
        "service": "Cardiology",
        "status": STATUS_AVAILABLE,
    },
    {
        "hospital": "Kokilaben Dhirubhai Ambani Hospital",
        "service": "Orthopedics",
        "status": STATUS_AVAILABLE,
    },
    {
        "hospital": "Kokilaben Dhirubhai Ambani Hospital",
        "service": "Blood Bank",
        "status": STATUS_LIMITED,
    },
    {
        "hospital": "Kokilaben Dhirubhai Ambani Hospital",
        "service": "Pharmacy",
        "status": STATUS_AVAILABLE,
    },

    # --------------------------------------------------------
    # CARE Hospitals
    # --------------------------------------------------------

    {
        "hospital": "CARE Hospitals",
        "service": "Emergency",
        "status": STATUS_AVAILABLE,
    },
    {
        "hospital": "CARE Hospitals",
        "service": "ICU",
        "status": STATUS_LIMITED,
    },
    {
        "hospital": "CARE Hospitals",
        "service": "MRI",
        "status": STATUS_AVAILABLE,
    },
    {
        "hospital": "CARE Hospitals",
        "service": "CT Scan",
        "status": STATUS_AVAILABLE,
    },
    {
        "hospital": "CARE Hospitals",
        "service": "Cardiology",
        "status": STATUS_AVAILABLE,
    },
    {
        "hospital": "CARE Hospitals",
        "service": "Orthopedics",
        "status": STATUS_AVAILABLE,
    },
    {
        "hospital": "CARE Hospitals",
        "service": "Blood Bank",
        "status": STATUS_UNKNOWN,
    },
    {
        "hospital": "CARE Hospitals",
        "service": "Pharmacy",
        "status": STATUS_AVAILABLE,
    },
]


# ============================================================
# Seed Hospitals
# ============================================================

def seed_hospitals() -> int:
    """Insert hospital records if they do not already exist."""

    inserted = 0

    with SessionLocal() as db:
        try:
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

        except Exception:
            db.rollback()
            raise

    return inserted


# ============================================================
# Seed Services
# ============================================================

def seed_services() -> int:
    """Insert medical service records if they do not already exist."""

    inserted = 0

    with SessionLocal() as db:
        try:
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

        except Exception:
            db.rollback()
            raise

    return inserted


# ============================================================
# Seed Hospital-Service Availability
# ============================================================

def seed_availability() -> int:
    """
    Insert hospital-service availability mappings.

    Existing mappings are skipped to prevent duplicates.
    """

    inserted = 0

    with SessionLocal() as db:
        try:
            for data in AVAILABILITY_MAPPINGS:

                status = data["status"]

                if status not in VALID_AVAILABILITY_STATUSES:
                    raise ValueError(
                        f"Invalid availability status: {status}"
                    )

                hospital = (
                    db.query(Hospital)
                    .filter(
                        Hospital.name == data["hospital"]
                    )
                    .first()
                )

                service = (
                    db.query(Service)
                    .filter(
                        Service.name == data["service"]
                    )
                    .first()
                )

                if hospital is None:
                    raise ValueError(
                        f"Hospital not found: {data['hospital']}"
                    )

                if service is None:
                    raise ValueError(
                        f"Service not found: {data['service']}"
                    )

                exists = (
                    db.query(HospitalServiceAvailability)
                    .filter(
                        HospitalServiceAvailability.hospital_id
                        == hospital.id,
                        HospitalServiceAvailability.service_id
                        == service.id,
                    )
                    .first()
                )

                if exists:
                    continue

                availability = HospitalServiceAvailability(
                    hospital_id=hospital.id,
                    service_id=service.id,
                    status=status,
                )

                db.add(availability)
                inserted += 1

            db.commit()

        except Exception:
            db.rollback()
            raise

    return inserted


# ============================================================
# Main Seed Process
# ============================================================

def main():
    """Create database tables and seed initial project data."""

    print("=" * 55)
    print("WELLNECT DATABASE SEED")
    print("=" * 55)

    try:
        print("Creating tables...")
        create_tables()

        print("Seeding hospitals...")
        hospitals_inserted = seed_hospitals()

        print("Seeding services...")
        services_inserted = seed_services()

        print("Seeding availability mappings...")
        availability_inserted = seed_availability()

        print()
        print("=" * 55)
        print("DATABASE SEED SUMMARY")
        print("=" * 55)

        print(
            f"Hospitals inserted     : {hospitals_inserted}"
        )
        print(
            f"Services inserted      : {services_inserted}"
        )
        print(
            f"Availability inserted  : {availability_inserted}"
        )

        print("=" * 55)
        print("Database setup completed successfully.")
        print("=" * 55)

    except Exception as error:
        print()
        print("=" * 55)
        print("DATABASE SETUP FAILED")
        print("=" * 55)
        print(f"Error: {error}")
        print("=" * 55)

        raise


if __name__ == "__main__":
    main()