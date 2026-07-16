from sqlalchemy.orm import Session
from sqlalchemy import func

from app.models.booking import Booking
from app.models.train import Train


def booking_report(db: Session):

    total_bookings = db.query(
        func.count(Booking.id)
    ).scalar()

    total_seats = db.query(
        func.sum(Booking.number_of_seats)
    ).scalar()

    return {
        "total_bookings": total_bookings or 0,
        "total_reserved_seats": total_seats or 0
    }


def train_report(db: Session):

    trains = db.query(Train).all()

    report = []

    for train in trains:

        booked = train.total_seats - train.available_seats

        report.append(
            {
                "train_id": train.id,
                "train_name": train.train_name,
                "source": train.source,
                "destination": train.destination,
                "total_seats": train.total_seats,
                "available_seats": train.available_seats,
                "booked_seats": booked
            }
        )

    return report