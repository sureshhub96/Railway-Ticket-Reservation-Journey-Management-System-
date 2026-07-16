from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db

from app.schemas.booking_schema import (
    BookingCreate,
    BookingResponse
)

from app.services.booking_service import (
    create_booking,
    get_all_bookings,
    get_booking,
    cancel_booking
)

router = APIRouter(
    prefix="/bookings",
    tags=["Bookings"]
)


@router.post("/", response_model=BookingResponse)
def book_ticket(
    booking: BookingCreate,
    db: Session = Depends(get_db)
):
    return create_booking(db, booking)


@router.get("/", response_model=list[BookingResponse])
def all_bookings(
    db: Session = Depends(get_db)
):
    return get_all_bookings(db)


@router.get("/{booking_id}", response_model=BookingResponse)
def booking_details(
    booking_id: int,
    db: Session = Depends(get_db)
):
    return get_booking(db, booking_id)


@router.delete("/{booking_id}")
def cancel(
    booking_id: int,
    db: Session = Depends(get_db)
):
    return cancel_booking(db, booking_id)