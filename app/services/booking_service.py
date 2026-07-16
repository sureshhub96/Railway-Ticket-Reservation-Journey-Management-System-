from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.models.booking import Booking
from app.models.train import Train
from app.schemas.booking_schema import BookingCreate


def create_booking(db: Session, booking: BookingCreate):

    train = db.query(Train).filter(
        Train.id == booking.train_id
    ).first()

    if not train:
        raise HTTPException(
            status_code=404,
            detail="Train not found"
        )

    # Check seat availability
    if train.available_seats <= 0:
        raise HTTPException(
            status_code=400,
            detail="No seats available"
        )

    # Reduce available seats
    train.available_seats -= 1

    db_booking = Booking(
        passenger_id=booking.passenger_id,
        train_id=booking.train_id,
        journey_date=booking.journey_date,
        seat_number=booking.seat_number
    )

    db.add(db_booking)
    db.commit()
    db.refresh(db_booking)

    return db_booking


def get_all_bookings(db: Session):

    return db.query(Booking).all()


def get_booking(db: Session, booking_id: int):

    booking = db.query(Booking).filter(
        Booking.id == booking_id
    ).first()

    if not booking:
        raise HTTPException(
            status_code=404,
            detail="Booking not found"
        )

    return booking


def cancel_booking(db: Session, booking_id: int):

    booking = get_booking(db, booking_id)

    train = db.query(Train).filter(
        Train.id == booking.train_id
    ).first()

    if train:
        train.available_seats += 1

    db.delete(booking)
    db.commit()

    return {
        "message": "Booking cancelled successfully"
    }