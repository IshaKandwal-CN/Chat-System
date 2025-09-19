from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from backend.app.db.session import get_db
from backend.app.services.user_service import create_user, get_all_users, get_user_by_id, get_user_by_username_or_email
from backend.app.schemas.user import UserCreate, UserResponse
from backend.app.models.user import User

router = APIRouter()

@router.get("/users", response_model=List[UserResponse])
def list_users(db: Session = Depends(get_db)):
    return get_all_users(db)

@router.get("/users/{user_id}", response_model=UserResponse)
def get_user(user_id: int, db: Session = Depends(get_db)):
    return get_user_by_id(db, user_id)

@router.post("/users", response_model=UserResponse)
def add_user(user: UserCreate, db: Session = Depends(get_db)):
    return create_user(db=db, user=user)

from fastapi import Body

@router.post("/login", response_model=UserResponse)
def login(identifier: str = Body(..., embed=True), db: Session = Depends(get_db)):
    """
    Login with username or email. Creates user if doesn't exist.
    """
    user = get_user_by_username_or_email(db, identifier)
    if not user:
        # Create new user
        user_data = UserCreate(username=identifier, email=identifier)
        user = create_user(db=db, user=user_data)
    return user
