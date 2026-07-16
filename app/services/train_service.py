from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.models.train import Train
from app.schemas.train_schema import TrainCreate, TrainUpdate


def create_train(db: Session, train: TrainCreate):

    db_train = Train(
        train_number=train.train_number,
        train_name=train.train_name,
        source=train.source,
        destination=train.destination,
        total_seats=train.total_seats,
        available_seats=train.total_seats
    )

    db.add(db_train)
    db.commit()
    db.refresh(db_train)

    return db_train


def get_all_trains(db: Session):
    return db.query(Train).all()


def get_train(db: Session, train_id: int):

    train = db.query(Train).filter(
        Train.id == train_id
    ).first()

    if not train:
        raise HTTPException(
            status_code=404,
            detail="Train not found"
        )

    return train


def update_train(
    db: Session,
    train_id: int,
    train: TrainUpdate
):

    db_train = get_train(db, train_id)

    update_data = train.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(db_train, key, value)

    db.commit()
    db.refresh(db_train)

    return db_train


def delete_train(db: Session, train_id: int):

    train = get_train(db, train_id)

    db.delete(train)
    db.commit()

    return {
        "message": "Train deleted successfully"
    }