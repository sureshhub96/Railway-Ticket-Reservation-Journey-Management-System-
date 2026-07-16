from pydantic import BaseModel, Field
from datetime import datetime


class TrainCreate(BaseModel):
    train_number: str
    train_name: str
    source: str
    destination: str
    total_seats: int = Field(..., gt=0)


class TrainUpdate(BaseModel):
    train_number: str | None = None
    train_name: str | None = None
    source: str | None = None
    destination: str | None = None
    total_seats: int | None = Field(default=None, gt=0)
    available_seats: int | None = Field(default=None, gt=0)


class TrainResponse(BaseModel):
    id: int
    train_number: str
    train_name: str
    source: str
    destination: str
    total_seats: int
    available_seats: int
    created_at: datetime

    model_config = {
        "from_attributes": True
    }