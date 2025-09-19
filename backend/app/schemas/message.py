# backend/app/schemas/message.py
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class MessageBase(BaseModel):
    content: str
    thread_id: int
    parent_id: Optional[int] = None
    user_id: int

class MessageCreate(MessageBase):
    user_id: int   # ✅ required

class MessageResponse(MessageBase):
    id: int
    created_at: datetime
    user_id: int
    replies: List["MessageResponse"] = []

    class Config:
        from_attributes = True  

MessageResponse.model_rebuild()  
