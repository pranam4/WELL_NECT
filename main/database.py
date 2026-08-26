"""
WellNect - Database Configuration
"""

from pathlib import Path
from os import getenv

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from model import Base


# ------------------------------------------------------------
# Configuration
# ------------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
ENV_FILE = BASE_DIR.parent / ".env"

load_dotenv(ENV_FILE)

DATABASE_URL = getenv("DATABASE_URL")

if not DATABASE_URL:
    raise RuntimeError(
        f"DATABASE_URL is not configured in {ENV_FILE}"
    )


# ------------------------------------------------------------
# Database
# ------------------------------------------------------------

engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
)


# ------------------------------------------------------------
# FastAPI dependency
# ------------------------------------------------------------

def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


# ------------------------------------------------------------
# Register all models
# ------------------------------------------------------------
def register_models():
    from service_model import Service
    from model import Hospital, User
    from availability_model import HospitalServiceAvailability

    return (
        Hospital,
        User,
        Service,
        HospitalServiceAvailability,
    )
# ------------------------------------------------------------
# Create tables
# ------------------------------------------------------------

def create_tables():
    register_models()
    Base.metadata.create_all(bind=engine)