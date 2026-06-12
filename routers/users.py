from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from core.database import SessionLocal
from models.user import User as DBUser
from schemas.user import User

from security import verify_token, require_admin

router = APIRouter()

# -------------------------
# DB DEPENDENCY (IMPORTANT FIX)
# -------------------------
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# -------------------------
# CREATE USER
# -------------------------
@router.post("/users")
def create_user(
    user: User,
    db: Session = Depends(get_db),
    payload: dict = Depends(verify_token)
):
    new_user = DBUser(
        name=user.name,
        age=user.age
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


# -------------------------
# GET ALL USERS
# -------------------------
@router.get("/users")
def get_users(
    db: Session = Depends(get_db),
    payload: dict = Depends(verify_token)
):
    return db.query(DBUser).all()


# -------------------------
# GET ONE USER
# -------------------------
@router.get("/users/{user_id}")
def get_user(
    user_id: int,
    db: Session = Depends(get_db),
    payload: dict = Depends(verify_token)
):
    user = db.query(DBUser).filter(DBUser.id == user_id).first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    return user


# -------------------------
# UPDATE USER
# -------------------------
@router.put("/users/{user_id}")
def update_user(
    user_id: int,
    user: User,
    db: Session = Depends(get_db),
    payload: dict = Depends(verify_token)
):
    db_user = db.query(DBUser).filter(DBUser.id == user_id).first()

    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")

    db_user.name = user.name
    db_user.age = user.age

    db.commit()
    db.refresh(db_user)

    return db_user


# -------------------------
# DELETE USER (ADMIN ONLY)
# -------------------------
@router.delete("/users/{user_id}")
def delete_user(
    user_id: int,
    db: Session = Depends(get_db),
    payload: dict = Depends(require_admin)
):
    user = db.query(DBUser).filter(DBUser.id == user_id).first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    db.delete(user)
    db.commit()

    return {"message": "User deleted by admin"}