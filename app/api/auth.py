from fastapi import APIRouter

from app.schemas.auth_schema import (
    UserRegister,
    UserLogin
)

from app.database.db import SessionLocal

from app.database.models import User

from app.utils.jwt_handler import (
    create_access_token
)

router = APIRouter()


@router.post("/register")
def register(user: UserRegister):

    db = SessionLocal()

    new_user = User(
        username=user.username,
        password=user.password,
        role=user.role
    )

    db.add(new_user)

    db.commit()

    db.refresh(new_user)

    db.close()

    return {
        "message": "User Registered"
    }


@router.post("/login")
def login(user: UserLogin):

    db = SessionLocal()

    db_user = (
        db.query(User)
        .filter(
            User.username ==
            user.username
        )
        .first()
    )

    db.close()

    if not db_user:
        return {
            "message": "User Not Found"
        }

    if db_user.password != user.password:
        return {
            "message": "Invalid Password"
        }

    token = create_access_token(
        {
            "username":
            db_user.username
        }
    )

    return {
        "access_token": token
    }