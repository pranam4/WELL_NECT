"""
WellNect - Service Availability Search

Member 3 - Week 2

Purpose:
    Find hospitals that have ALL requested services
    marked as Available.
"""

from sqlalchemy import func
from sqlalchemy.orm import Session

from model import Hospital
from service_model import Service
from availability_model import HospitalServiceAvailability


def find_hospitals_by_services(
    db: Session,
    services: list[str],
):
    """
    Find hospitals that have ALL requested services
    with status = Available.

    Example:

        services = ["MRI", "Emergency"]

    The hospital must have:

        MRI       -> Available
        Emergency -> Available

    to be included in the result.
    """

    # ========================================================
    # 1. Validate input
    # ========================================================

    if not services:
        return []

    # Remove empty values and surrounding spaces
    requested_services = [
        service.strip()
        for service in services
        if service and service.strip()
    ]

    if not requested_services:
        return []

    # ========================================================
    # 2. Remove duplicate services
    # ========================================================

    unique_services = []

    for service in requested_services:

        if service.lower() not in [
            existing.lower()
            for existing in unique_services
        ]:
            unique_services.append(service)

    requested_services = unique_services

    # ========================================================
    # 3. Convert requested services to lowercase
    #
    # This allows:
    #
    # MRI
    # mri
    # Mri
    #
    # to all work.
    # ========================================================

    requested_services_lower = [
        service.lower()
        for service in requested_services
    ]

    # ========================================================
    # 4. Search hospitals
    # ========================================================

    query = (
        db.query(Hospital)
        .join(
            HospitalServiceAvailability,
            Hospital.id
            == HospitalServiceAvailability.hospital_id,
        )
        .join(
            Service,
            Service.id
            == HospitalServiceAvailability.service_id,
        )
        .filter(
            func.lower(Service.name).in_(
                requested_services_lower
            )
        )
        .filter(
            func.lower(
                HospitalServiceAvailability.status
            ) == "available"
        )
        .group_by(Hospital.id)
        .having(
            func.count(
                func.distinct(Service.id)
            )
            == len(requested_services)
        )
        .order_by(
            Hospital.rating.desc()
        )
    )

    # ========================================================
    # 5. Return matching hospitals
    # ========================================================

    return query.all()