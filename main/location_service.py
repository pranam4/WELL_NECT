"""
WellNect - Location Foundation

Member 9:
    Location Foundation

Purpose:
    Accept user latitude and longitude and provide
    hospital coordinates stored in the database.
"""

from sqlalchemy.orm import Session

from model import Hospital


def get_location_data(
    db: Session,
    latitude: float,
    longitude: float,
):
    """
    Return the user's coordinates along with the
    coordinates of hospitals stored in the database.
    """

    hospitals = (
        db.query(Hospital)
        .order_by(Hospital.id)
        .all()
    )

    hospital_locations = []

    for hospital in hospitals:

        hospital_locations.append({
            "id": hospital.id,
            "name": hospital.name,
            "city": hospital.city,
            "latitude": hospital.latitude,
            "longitude": hospital.longitude,
        })

    return {
        "user_location": {
            "latitude": latitude,
            "longitude": longitude,
        },
        "hospitals": hospital_locations,
    }