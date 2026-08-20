
"""
WellNect - Database Configuration

Responsibilities:
    1. Load PostgreSQL configuration from .env
    2. Create SQLAlchemy database engine
    3. Create database sessions
    4. Provide FastAPI database dependency
    5. Test PostgreSQL connection
    6. Create SQLAlchemy tables
    7. Insert Member 1 sample hospital data
    8. Validate the created hospital table
    9. Validate stored hospital records

Run:
    python database.py
"""

import os
from pathlib import Path
from typing import Generator

from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.orm import Session, sessionmaker

# IMPORTANT:
# Base and Hospital are defined in model.py.
# database.py uses the SAME Base for table creation.
from model import Base, Hospital


# ============================================================
# 1. PROJECT CONFIGURATION
# ============================================================

# Current file:
#
# WELL_NECT/
# ├── .env
# └── main/
#     ├── database.py
#     ├── model.py
#     └── main.py
#
# parent.parent points to:
#
# WELL_NECT/

BASE_DIR = Path(__file__).resolve().parent.parent


# ============================================================
# 2. LOAD ENVIRONMENT VARIABLES
# ============================================================

ENV_FILE = BASE_DIR / ".env"

load_dotenv(ENV_FILE)


# ============================================================
# 3. DATABASE CONFIGURATION
# ============================================================

DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise RuntimeError(
        "DATABASE_URL is not configured.\n"
        f"Expected .env file: {ENV_FILE}\n"
        "Please add DATABASE_URL to the .env file."
    )


# ============================================================
# 4. DATABASE ENGINE
# ============================================================

engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
)


# ============================================================
# 5. DATABASE SESSION
# ============================================================

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
)


# ============================================================
# 6. FASTAPI DATABASE DEPENDENCY
# ============================================================

def get_db() -> Generator[Session, None, None]:
    """
    Provides a SQLAlchemy database session to FastAPI.

    The session is automatically closed after
    the request is completed.
    """

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


# ============================================================
# 7. TEST DATABASE CONNECTION
# ============================================================

def test_database_connection() -> bool:
    """
    Tests the PostgreSQL connection.

    SELECT 1 does not read or modify project data.
    It simply verifies that PostgreSQL accepts a query.

    Returns:
        True  -> connection successful
        False -> connection failed
    """

    try:

        with engine.connect() as connection:

            connection.execute(
                text("SELECT 1")
            )

        return True

    except Exception as error:

        print(
            f"Database connection failed: {error}"
        )

        return False


# ============================================================
# 8. CREATE DATABASE TABLES
# ============================================================

def create_tables() -> None:
    """
    Creates all SQLAlchemy tables registered in Base.metadata.

    At the current stage this includes:

        hospitals

    Later, when Service and Availability models are added,
    their tables will also be created through this same function.
    """

    print("Creating database tables...")

    # --------------------------------------------------------
    # Show what SQLAlchemy knows about
    # --------------------------------------------------------

    registered_tables = list(
        Base.metadata.tables.keys()
    )

    print(
        "Registered SQLAlchemy tables:",
        registered_tables,
    )

    if "hospitals" not in registered_tables:
        raise RuntimeError(
            "The 'hospitals' table is not registered in "
            "Base.metadata. Check model.py."
        )

    # --------------------------------------------------------
    # Create all registered tables
    # --------------------------------------------------------

    Base.metadata.create_all(
        bind=engine
    )

    # --------------------------------------------------------
    # Verify directly in PostgreSQL
    # --------------------------------------------------------

    with engine.connect() as connection:

        result = connection.execute(
            text(
                """
                SELECT table_name
                FROM information_schema.tables
                WHERE table_schema = 'public'
                AND table_name = 'hospitals'
                """
            )
        )

        table_exists = result.fetchone() is not None

    if not table_exists:

        raise RuntimeError(
            "SQLAlchemy completed create_all(), but PostgreSQL "
            "does not contain the 'hospitals' table."
        )

    print(
        "Hospital table creation : SUCCESS"
    )


# ============================================================
# 9. MEMBER 1 SAMPLE HOSPITAL DATA
# ============================================================

SAMPLE_HOSPITALS = [
    {
        "name": "Apollo Hospitals",
        "address": "21 Greams Lane, Off Greams Road",
        "city": "Chennai",
        "latitude": 13.0569,
        "longitude": 80.2425,
        "contact": "+91-44-28293333",
        "rating": 4.6,
    },
    {
        "name": "Fortis Hospital",
        "address": "Bannerghatta Road",
        "city": "Bengaluru",
        "latitude": 12.8958,
        "longitude": 77.5970,
        "contact": "+91-80-66214444",
        "rating": 4.5,
    },
    {
        "name": "Max Super Speciality Hospital",
        "address": "Press Enclave Road, Saket",
        "city": "New Delhi",
        "latitude": 28.5273,
        "longitude": 77.2149,
        "contact": "+91-11-26515050",
        "rating": 4.4,
    },
    {
        "name": "Kokilaben Dhirubhai Ambani Hospital",
        "address": "Rao Saheb Achutrao Patwardhan Marg",
        "city": "Mumbai",
        "latitude": 19.1416,
        "longitude": 72.8256,
        "contact": "+91-22-42696969",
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
# 10. SEED HOSPITAL DATA
# ============================================================

def seed_hospitals() -> None:
    """
    Inserts the Member 1 sample hospitals.

    Duplicate detection uses:

        hospital name + city

    Existing hospitals are skipped.
    """

    print("Seeding hospital data...")

    db = SessionLocal()

    inserted = 0
    skipped = 0

    try:

        for hospital_data in SAMPLE_HOSPITALS:

            # ------------------------------------------------
            # Check whether hospital already exists
            # ------------------------------------------------

            existing_hospital = (
                db.query(Hospital)
                .filter(
                    Hospital.name
                    == hospital_data["name"],
                    Hospital.city
                    == hospital_data["city"],
                )
                .first()
            )

            # ------------------------------------------------
            # Skip duplicate
            # ------------------------------------------------

            if existing_hospital:

                skipped += 1
                continue

            # ------------------------------------------------
            # Create new hospital
            # ------------------------------------------------

            hospital = Hospital(
                **hospital_data
            )

            db.add(hospital)

            inserted += 1

        # ----------------------------------------------------
        # Save changes
        # ----------------------------------------------------

        db.commit()

        print(
            f"Sample hospitals inserted : {inserted}"
        )

        print(
            f"Existing hospitals skipped : {skipped}"
        )

    except Exception as error:

        db.rollback()

        print(
            f"Hospital seed failed: {error}"
        )

        raise

    finally:

        db.close()


# ============================================================
# 11. VALIDATE HOSPITAL DATA
# ============================================================

def validate_hospitals() -> None:
    """
    Reads the hospitals currently stored in PostgreSQL
    and displays them.
    """

    print("\nValidating hospital data...")

    db = SessionLocal()

    try:

        hospitals = (
            db.query(Hospital)
            .order_by(Hospital.id)
            .all()
        )

        print("-" * 80)

        if not hospitals:

            print(
                "No hospitals found in the database."
            )

        else:

            for hospital in hospitals:

                print(
                    f"ID: {hospital.id} | "
                    f"Name: {hospital.name} | "
                    f"City: {hospital.city} | "
                    f"Rating: {hospital.rating}"
                )

        print("-" * 80)

        print(
            f"Total hospitals: {len(hospitals)}"
        )

    finally:

        db.close()


# ============================================================
# 12. VERIFY DATABASE TABLES
# ============================================================

def verify_database_tables() -> None:
    """
    Displays the tables currently present in PostgreSQL.
    """

    print("\nPostgreSQL tables:")

    with engine.connect() as connection:

        result = connection.execute(
            text(
                """
                SELECT table_name
                FROM information_schema.tables
                WHERE table_schema = 'public'
                ORDER BY table_name
                """
            )
        )

        tables = result.fetchall()

    if not tables:

        print("No tables found.")

    else:

        for table in tables:

            print(
                f"  - {table[0]}"
            )


# ============================================================
# 13. COMPLETE DATABASE SETUP
# ============================================================

def setup_database() -> None:
    """
    Performs the complete WellNect database setup.

    Order:

        1. Test PostgreSQL
        2. Create tables
        3. Verify tables
        4. Insert hospitals
        5. Validate hospital data
    """

    print("=" * 60)
    print("WELLNECT DATABASE SETUP")
    print("=" * 60)

    # --------------------------------------------------------
    # STEP 1
    # --------------------------------------------------------

    if not test_database_connection():

        raise RuntimeError(
            "PostgreSQL connection failed.\n"
            "Check PostgreSQL server and .env configuration."
        )

    print(
        "Database connection : SUCCESS"
    )

    # --------------------------------------------------------
    # STEP 2
    # --------------------------------------------------------

    create_tables()

    # --------------------------------------------------------
    # STEP 3
    # --------------------------------------------------------

    verify_database_tables()

    # --------------------------------------------------------
    # STEP 4
    # --------------------------------------------------------

    seed_hospitals()

    # --------------------------------------------------------
    # STEP 5
    # --------------------------------------------------------

    validate_hospitals()

    print("=" * 60)
    print(
        "DATABASE SETUP COMPLETED SUCCESSFULLY"
    )
    print("=" * 60)


# ============================================================
# 14. RUN DIRECTLY
# ============================================================

if __name__ == "__main__":

    setup_database()

