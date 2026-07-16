from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.train_schema import (
    TrainCreate,
    TrainUpdate,
    TrainResponse
)

from app.services.train_service import (
    create_train,
    get_all_trains,
    get_train,
    update_train,
    delete_train
)

router = APIRouter(
    prefix="/trains",
    tags=["Trains"]
)


@router.post("/", response_model=TrainResponse)
def add_train(
    train: TrainCreate,
    db: Session = Depends(get_db)
):
    return create_train(db, train)


@router.get("/", response_model=list[TrainResponse])
def all_trains(db: Session = Depends(get_db)):
    return get_all_trains(db)


@router.get("/{train_id}", response_model=TrainResponse)
def one_train(
    train_id: int,
    db: Session = Depends(get_db)
):
    return get_train(db, train_id)


@router.put("/{train_id}", response_model=TrainResponse)
def edit_train(
    train_id: int,
    train: TrainUpdate,
    db: Session = Depends(get_db)
):
    return update_train(db, train_id, train)


@router.delete("/{train_id}")
def remove_train(
    train_id: int,
    db: Session = Depends(get_db)
):
    return delete_train(db, train_id)