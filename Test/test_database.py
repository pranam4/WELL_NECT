"""
WellNect - Database Integration Validation

Member 4 - Week 1

Purpose:
    Validate the integration between:
    1. Hospitals
    2. Services
    3. Hospital-Service Availability
    4. PostgreSQL database
"""

from sqlalchemy import text

from database import SessionLocal
from model import Hospital
from service_model import Service
from availability_model import HospitalServiceAvailability


# ------------------------------------------------------------
# Database Connection Check
# ------------------------------------------------------------

def check_database_connection():
    """Check whether PostgreSQL is reachable."""

    with SessionLocal() as db:
        db.execute(text("SELECT 1"))

    print("Database connection       : OK")


# ------------------------------------------------------------
# Hospital Validation
# ------------------------------------------------------------

def check_hospitals():
    """Check hospital records."""

    with SessionLocal() as db:
        hospitals = (
            db.query(Hospital)
            .order_by(Hospital.id)
            .all()
        )

        print(
            f"Hospitals table           : "
            f"OK ({len(hospitals)} records)"
        )

        return hospitals


# ------------------------------------------------------------
# Service Validation
# ------------------------------------------------------------

def check_services():
    """Check service records."""

    with SessionLocal() as db:
        services = (
            db.query(Service)
            .order_by(Service.id)
            .all()
        )

        print(
            f"Services table            : "
            f"OK ({len(services)} records)"
        )

        return services


# ------------------------------------------------------------
# Availability Validation
# ------------------------------------------------------------

def check_availability():
    """Check hospital-service availability records."""

    with SessionLocal() as db:
        mappings = (
            db.query(HospitalServiceAvailability)
            .all()
        )

        print(
            f"Availability table        : "
            f"OK ({len(mappings)} records)"
        )

        return mappings


# ------------------------------------------------------------
# Relationship Validation
# ------------------------------------------------------------

def check_relationships():
    """
    Verify that every availability mapping refers to
    an existing hospital and service.
    """

    with SessionLocal() as db:

        mappings = (
            db.query(HospitalServiceAvailability)
            .all()
        )

        invalid_mappings = []

        for mapping in mappings:

            hospital = (
                db.query(Hospital)
                .filter(
                    Hospital.id == mapping.hospital_id
                )
                .first()
            )

            service = (
                db.query(Service)
                .filter(
                    Service.id == mapping.service_id
                )
                .first()
            )

            if hospital is None or service is None:
                invalid_mappings.append(mapping.id)

        if invalid_mappings:

            print("Relationships             : FAILED")

            print(
                f"Invalid mappings          : "
                f"{invalid_mappings}"
            )

            return False

        print("Relationships             : OK")

        return True


# ------------------------------------------------------------
# Availability Sample
# ------------------------------------------------------------

def display_sample_records():
    """
    Display a few hospital-service availability
    records for manual verification.
    """

    with SessionLocal() as db:

        mappings = (
            db.query(HospitalServiceAvailability)
            .order_by(
                HospitalServiceAvailability.id
            )
            .limit(10)
            .all()
        )

        print()
        print("Sample availability records:")
        print("-" * 75)

        for mapping in mappings:

            hospital = (
                db.query(Hospital)
                .filter(
                    Hospital.id == mapping.hospital_id
                )
                .first()
            )

            service = (
                db.query(Service)
                .filter(
                    Service.id == mapping.service_id
                )
                .first()
            )

            if hospital and service:

                print(
                    f"{hospital.name:<40} | "
                    f"{service.name:<15} | "
                    f"{mapping.status}"
                )

        print("-" * 75)


# ------------------------------------------------------------
# Database Summary
# ------------------------------------------------------------

def display_summary():
    """Display overall database statistics."""

    with SessionLocal() as db:

        hospital_count = (
            db.query(Hospital).count()
        )

        service_count = (
            db.query(Service).count()
        )

        availability_count = (
            db.query(
                HospitalServiceAvailability
            ).count()
        )

        print()
        print("=" * 60)
        print("WELLNECT DATABASE INTEGRATION SUMMARY")
        print("=" * 60)

        print(
            f"Hospitals                 : "
            f"{hospital_count}"
        )

        print(
            f"Services                  : "
            f"{service_count}"
        )

        print(
            f"Availability mappings     : "
            f"{availability_count}"
        )

        print("=" * 60)


# ------------------------------------------------------------
# Main Validation
# ------------------------------------------------------------

def main():
    """Run all database validation checks."""

    print("=" * 60)
    print("WELLNECT DATABASE VALIDATION")
    print("=" * 60)

    try:

        check_database_connection()

        check_hospitals()

        check_services()

        check_availability()

        relationships_ok = check_relationships()

        display_sample_records()

        display_summary()

        print()

        if relationships_ok:
            print("DATABASE VALIDATION : PASSED")
        else:
            print("DATABASE VALIDATION : FAILED")

        print("=" * 60)

    except Exception as error:

        print()
        print("DATABASE VALIDATION : FAILED")
        print(f"Error: {error}")
        print("=" * 60)


# ------------------------------------------------------------
# Program Entry Point
# ------------------------------------------------------------

if __name__ == "__main__":
    main()