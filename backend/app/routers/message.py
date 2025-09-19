from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from backend.app.db.session import get_db
from backend.app.services import message_service
from backend.app.schemas.message import MessageCreate, MessageResponse

router = APIRouter()


# 🔹 Create a message (normal or reply)
@router.post("/messages", response_model=MessageResponse)
def create_message(message: MessageCreate, db: Session = Depends(get_db)):
    return message_service.create_message(db, message)


# 🔹 Get all messages in a thread (open to everyone)
@router.get("/threads/{thread_id}/messages", response_model=List[MessageResponse])
def get_messages(thread_id: int, db: Session = Depends(get_db)):
    return message_service.get_messages_by_thread(db, thread_id)


# 🔹 Get single message
@router.get("/messages/{message_id}", response_model=MessageResponse)
def get_message(message_id: int, db: Session = Depends(get_db)):
    result = message_service.get_message_by_id(db, message_id)
    if not result:
        raise HTTPException(status_code=404, detail="Message not found")
    return result


# 🔹 Get direct replies for a message
@router.get("/messages/{message_id}/replies", response_model=List[MessageResponse])
def get_replies(message_id: int, db: Session = Depends(get_db)):
    return message_service.get_replies(db, message_id)
