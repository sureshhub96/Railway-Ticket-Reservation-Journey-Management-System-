from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db

from app.schemas.journey_schema import (
    JourneyCreate,
    JourneyUpdate,
    JourneyResponse
)

from app.services.journey_service import (
    create_journey,
    get_all_journeys,
    get_journey,
    update_journey,
    delete_journey
)

router = APIRouter(
    prefix="/journeys",
    tags=["Journeys"]
)


@router.post("/", response_model=JourneyResponse)
def add_journey(
    journey: JourneyCreate,
    db: Session = Depends(get_db)
):
    return create_journey(db, journey)


@router.get("/", response_model=list[JourneyResponse])
def all_journeys(
    db: Session = Depends(get_db)
):
    return get_all_journeys(db)


@router.get("/{journey_id}", response_model=JourneyResponse)
def one_journey(
    journey_id: int,
    db: Session = Depends(get_db)
):
    return get_journey(db, journey_id)


@router.put("/{journey_id}", response_model=JourneyResponse)
def edit_journey(
    journey_id: int,
    journey: JourneyUpdate,
    db: Session = Depends(get_db)
):
    return update_journey(db, journey_id, journey)


@router.delete("/{journey_id}")
def remove_journey(
    journey_id: int,
    db: Session = Depends(get_db)
):
    return delete_journey(db, journey_id)