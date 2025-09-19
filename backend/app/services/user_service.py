from sqlalchemy.orm import Session
from fastapi import HTTPException
from backend.app.models.user import User
from backend.app.schemas.user import UserCreate


def create_user(db: Session, user: UserCreate):
    existing_user = db.query(User).filter(User.email == user.email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered.")

    new_user = User(
        username=user.username,
        email=user.email,
        
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

def get_all_users(db: Session):
    return db.query(User).all()

def get_user_by_id(db: Session, user_id: int):
    return db.query(User).filter(User.id == user_id).first()

def get_user_by_username_or_email(db: Session, identifier: str):
    return db.query(User).filter(
        (User.username == identifier) | (User.email == identifier)
    ).first()
