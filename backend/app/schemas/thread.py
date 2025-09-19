from pydantic import BaseModel
from typing import List
from backend.app.schemas.message import MessageResponse


class ThreadBase(BaseModel):
    title: str


class ThreadCreate(ThreadBase):
    pass


class ThreadResponse(ThreadBase):
    id: int
    messages: List[MessageResponse] = []  

    class Config:
        from_attributes = True


ThreadResponse.model_rebuild()
