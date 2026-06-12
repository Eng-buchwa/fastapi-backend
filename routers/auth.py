from fastapi import APIRouter, HTTPException
from core.database import SessionLocal
from models.user import User as DBUser
from schemas.user import UserCreate, UserLogin
from services.auth_service import (
    hash_password,
    verify_password,
    create_access_token
)

router = APIRouter()


# REGISTER
@router.post("/register")
def register(user: UserCreate):
    db = SessionLocal()

    hashed_pw = hash_password(user.password)

    new_user = DBUser(
        name=user.name,
        age=user.age,
        password=hashed_pw
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    db.close()

    return {"message": "User registered"}


# LOGIN
@router.post("/login")
def login(user: UserLogin):
    db = SessionLocal()

    db_user = db.query(DBUser).filter(DBUser.name == user.name).first()

    db.close()

    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")

    if not verify_password(user.password, db_user.password):
        raise HTTPException(status_code=401, detail="Incorrect password")

    token = create_access_token({
        "user_id": db_user.id,
        "role": db_user.role
    })

    return {
        "access_token": token,
        "token_type": "bearer"
    }