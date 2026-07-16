from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.models.journey import Journey
from app.schemas.journey_schema import (
    JourneyCreate,
    JourneyUpdate
)


def create_journey(db: Session, journey: JourneyCreate):

    db_journey = Journey(**journey.dict())

    db.add(db_journey)
    db.commit()
    db.refresh(db_journey)

    return db_journey


def get_all_journeys(db: Session):
    return db.query(Journey).all()


def get_journey(db: Session, journey_id: int):

    journey = db.query(Journey).filter(
        Journey.id == journey_id
    ).first()

    if not journey:
        raise HTTPException(
            404,
            "Journey not found"
        )

    return journey


def update_journey(
    db: Session,
    journey_id: int,
    journey: JourneyUpdate
):

    db_journey = get_journey(db, journey_id)

    for key, value in journey.dict(exclude_unset=True).items():
        setattr(db_journey, key, value)

    db.commit()
    db.refresh(db_journey)

    return db_journey


def delete_journey(db: Session, journey_id: int):

    journey = get_journey(db, journey_id)

    db.delete(journey)
    db.commit()

    return {
        "message": "Journey deleted successfully"
    }