from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db

from app.schemas.auth_schema import (
    UserRegister,
    UserLogin,
    UserResponse,
    Token
)

from app.services.auth_service import (
    register_user,
    login_user
)

router = APIRouter()


@router.post(
    "/register",
    response_model=UserResponse,
    status_code=201
)
def register(
    user: UserRegister,
    db: Session = Depends(get_db)
):
    result = register_user(user, db)
    return result["user"]


@router.post(
    "/login",
    response_model=Token
)
def login(
    user: UserLogin,
    db: Session = Depends(get_db)
):
    return login_user(user, db)