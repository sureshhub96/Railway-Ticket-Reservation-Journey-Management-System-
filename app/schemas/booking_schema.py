from pydantic import BaseModel
from datetime import date, datetime


class BookingCreate(BaseModel):
    passenger_id: int
    train_id: int
    journey_date: date
    seat_number: int


class BookingResponse(BaseModel):
    id: int
    passenger_id: int
    train_id: int
    journey_date: date
    seat_number: int | None
    ticket_status: str
    created_at: datetime

    model_config = {
        "from_attributes": True
    }