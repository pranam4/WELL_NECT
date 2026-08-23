"""
WellNect - Hospital Search Service

Member 2 - Week 2

Purpose:
    Provides reusable hospital search functionality based on
    hospital name, city, address, and contact information.
"""

from sqlalchemy import or_
from sqlalchemy.orm import Session

from model import Hospital


def search_hospitals(
    db: Session,
    search: str | None = None,
    city: str | None = None,
):
    """
    Search hospitals using optional search text and city.

    search:
        Searches hospital name, city, address, and contact.

    city:
        Filters hospitals by city.

    Returns:
        List of hospitals ordered by rating.
    """

    query = db.query(Hospital)

    # General search
    if search:
        search_pattern = f"%{search.strip()}%"

        query = query.filter(
            or_(
                Hospital.name.ilike(search_pattern),
                Hospital.city.ilike(search_pattern),
                Hospital.address.ilike(search_pattern),
                Hospital.contact.ilike(search_pattern),
            )
        )

    # City filter
    if city:
        city_pattern = f"%{city.strip()}%"

        query = query.filter(
            Hospital.city.ilike(city_pattern)
        )

    # Highest-rated hospitals first
    return (
        query
        .order_by(Hospital.rating.desc())
        .all()
    )