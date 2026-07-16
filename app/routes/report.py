from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db

from app.services.report_service import (
    booking_report,
    train_report
)

router = APIRouter(
    prefix="/reports",
    tags=["Reports"]
)


@router.get("/bookings")
def bookings_report(
    db: Session = Depends(get_db)
):
    return booking_report(db)


@router.get("/trains")
def trains_report(
    db: Session = Depends(get_db)
):
    return train_report(db)