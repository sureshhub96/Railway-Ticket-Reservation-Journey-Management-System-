from sqlalchemy import Column, Integer, String, Date, DateTime, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship

from app.database import Base


class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True, index=True)

    passenger_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    train_id = Column(Integer, ForeignKey("trains.id"), nullable=False)

    journey_date = Column(Date, nullable=False)

    seat_number = Column(Integer, nullable=True)

    ticket_status = Column(String(30), default="Booked")

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    passenger = relationship("User", back_populates="bookings")

    train = relationship("Train", back_populates="bookings")

    journey = relationship(
        "Journey",
        back_populates="booking",
        uselist=False
    )