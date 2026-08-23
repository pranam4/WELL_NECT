"""
WellNect - Hospital Comparison Engine

Member 8:
    Hospital Comparison Engine
"""

from sqlalchemy import func
from sqlalchemy.orm import Session

from model import Hospital
from service_model import Service
from availability_model import HospitalServiceAvailability


MIN_HOSPITALS = 2
MAX_HOSPITALS = 4


def compare_hospitals(
    db: Session,
    hospital_ids: list[int],
    services: list[str] | None = None,
):
    """
    Compare 2 to 4 hospitals.

    Comparison is based on:
        - Hospital rating
        - Requested service availability
        - Service match percentage
    """

    # --------------------------------------------------------
    # Remove duplicate hospital IDs
    # --------------------------------------------------------

    hospital_ids = list(
        dict.fromkeys(hospital_ids)
    )

    # --------------------------------------------------------
    # Validate hospital count
    # --------------------------------------------------------

    if len(hospital_ids) < MIN_HOSPITALS:
        raise ValueError(
            "At least 2 hospitals are required for comparison."
        )

    if len(hospital_ids) > MAX_HOSPITALS:
        raise ValueError(
            "A maximum of 4 hospitals can be compared."
        )

    # --------------------------------------------------------
    # Get hospitals
    # --------------------------------------------------------

    hospitals = (
        db.query(Hospital)
        .filter(Hospital.id.in_(hospital_ids))
        .all()
    )

    found_ids = {
        hospital.id
        for hospital in hospitals
    }

    missing_ids = [
        hospital_id
        for hospital_id in hospital_ids
        if hospital_id not in found_ids
    ]

    if missing_ids:
        raise ValueError(
            f"Hospital(s) not found: {missing_ids}"
        )

    # --------------------------------------------------------
    # Normalize services
    # --------------------------------------------------------

    requested_services = []

    if services:

        for service in services:

            if service is None:
                continue

            service_name = service.strip().lower()

            if service_name:
                requested_services.append(
                    service_name
                )

    requested_services = list(
        dict.fromkeys(requested_services)
    )

    # --------------------------------------------------------
    # Validate services
    # --------------------------------------------------------

    if requested_services:

        service_records = (
            db.query(Service)
            .filter(
                func.lower(Service.name).in_(
                    requested_services
                )
            )
            .all()
        )

        found_service_names = {
            service.name.lower()
            for service in service_records
        }

        missing_services = [
            service
            for service in requested_services
            if service not in found_service_names
        ]

        if missing_services:
            raise ValueError(
                f"Service(s) not found: {missing_services}"
            )

    # --------------------------------------------------------
    # Get availability information
    # --------------------------------------------------------

    availability_rows = (
        db.query(
            HospitalServiceAvailability.hospital_id,
            Service.name,
            Service.category,
            HospitalServiceAvailability.status,
        )
        .join(
            Service,
            Service.id
            == HospitalServiceAvailability.service_id,
        )
        .filter(
            HospitalServiceAvailability.hospital_id.in_(
                hospital_ids
            )
        )
        .all()
    )

    # --------------------------------------------------------
    # Create lookup
    # --------------------------------------------------------

    availability_lookup = {}

    for row in availability_rows:

        if row.hospital_id not in availability_lookup:
            availability_lookup[
                row.hospital_id
            ] = {}

        availability_lookup[
            row.hospital_id
        ][row.name.lower()] = {
            "name": row.name,
            "category": row.category,
            "status": row.status,
        }

    # --------------------------------------------------------
    # Build comparison results
    # --------------------------------------------------------

    comparison_results = []

    for hospital in hospitals:

        available_services = []
        service_details = []

        hospital_services = availability_lookup.get(
            hospital.id,
            {},
        )

        # ----------------------------------------------------
        # Check requested services
        # ----------------------------------------------------

        for service_name in requested_services:

            service_info = hospital_services.get(
                service_name
            )

            if service_info is None:

                service_details.append({
                    "name": service_name,
                    "category": None,
                    "status": "Unknown",
                })

                continue

            status = service_info["status"]

            service_details.append({
                "name": service_info["name"],
                "category": service_info["category"],
                "status": status,
            })

            if status.lower() == "available":

                available_services.append(
                    service_info["name"]
                )

        # ----------------------------------------------------
        # Calculate match percentage
        # ----------------------------------------------------

        total_services = len(
            requested_services
        )

        available_count = len(
            available_services
        )

        if total_services > 0:

            match_percentage = round(
                (
                    available_count
                    / total_services
                ) * 100,
                2,
            )

        else:

            match_percentage = 0

        # ----------------------------------------------------
        # Add hospital result
        # ----------------------------------------------------

        comparison_results.append({
            "id": hospital.id,
            "name": hospital.name,
            "address": hospital.address,
            "city": hospital.city,
            "contact": hospital.contact,
            "latitude": hospital.latitude,
            "longitude": hospital.longitude,
            "rating": hospital.rating,

            "comparison": {
                "requested_services": requested_services,
                "available_services": available_services,
                "service_match_percentage":
                    match_percentage,
                "service_details": service_details,
            },
        })

    # --------------------------------------------------------
    # Sort
    #
    # First: service match
    # Second: rating
    # --------------------------------------------------------

    comparison_results.sort(
        key=lambda hospital: (
            hospital["comparison"][
                "service_match_percentage"
            ],
            hospital["rating"] or 0,
        ),
        reverse=True,
    )

    # --------------------------------------------------------
    # Add ranking
    # --------------------------------------------------------

    for rank, hospital in enumerate(
        comparison_results,
        start=1,
    ):

        hospital["comparison"]["rank"] = rank

    # --------------------------------------------------------
    # Return dictionary
    # --------------------------------------------------------

    return {
        "status": "success",
        "count": len(comparison_results),
        "requested_services": requested_services,
        "hospitals": comparison_results,
    }