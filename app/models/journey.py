from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship

from app.database import Base


class Journey(Base):
    __tablename__ = "journeys"

    id = Column(Integer, primary_key=True, index=True)

    booking_id = Column(Integer, ForeignKey("bookings.id"), unique=True)

    passenger_id = Column(Integer, ForeignKey("users.id"))

    train_id = Column(Integer, ForeignKey("trains.id"))

    start_time = Column(DateTime(timezone=True), nullable=True)

    end_time = Column(DateTime(timezone=True), nullable=True)

    status = Column(String(30), default="Started")

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    booking = relationship("Booking", back_populates="journey")