from pydantic import BaseModel
from datetime import datetime


class JourneyBase(BaseModel):
    booking_id: int
    passenger_id: int
    train_id: int
    start_time: datetime | None = None
    end_time: datetime | None = None
    status: str = "Started"


class JourneyCreate(JourneyBase):
    pass


class JourneyUpdate(BaseModel):
    start_time: datetime | None = None
    end_time: datetime | None = None
    status: str | None = None


class JourneyResponse(JourneyBase):
    id: int
    created_at: datetime

    model_config = {
        "from_attributes": True
    }