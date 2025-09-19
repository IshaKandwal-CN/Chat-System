from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from backend.app.db.session import get_db
from backend.app.services import thread_service
from backend.app.schemas.thread import ThreadCreate, ThreadResponse
from backend.app.models.thread import Thread   # ✅ FIX added import

router = APIRouter()


# ✅ Create a thread
@router.post("/threads", response_model=ThreadResponse)
def create_thread(
    thread: ThreadCreate,
    db: Session = Depends(get_db),
):
    return thread_service.create_thread(db, thread)


# ✅ Get all threads (public)
@router.get("/threads", response_model=List[ThreadResponse])
def get_threads(db: Session = Depends(get_db)):
    return thread_service.get_all_threads(db)


# ✅ Get a single thread by id (public)
@router.get("/threads/{thread_id}", response_model=ThreadResponse)
def get_thread(thread_id: int, db: Session = Depends(get_db)):
    thread = thread_service.get_thread_by_id(db, thread_id)
    if not thread:
        raise HTTPException(status_code=404, detail="Thread not found")
    return thread


# ✅ Update a thread
@router.put("/threads/{thread_id}")
def update_thread(thread_id: int, title: str, db: Session = Depends(get_db)):
    thread = db.query(Thread).filter(Thread.id == thread_id).first()
    if not thread:
        raise HTTPException(status_code=404, detail="Thread not found")
    thread.title = title
    db.commit()
    db.refresh(thread)
    return thread


# ✅ Delete a thread
@router.delete("/threads/{thread_id}")
def delete_thread(thread_id: int, db: Session = Depends(get_db)):
    thread = db.query(Thread).filter(Thread.id == thread_id).first()
    if not thread:
        raise HTTPException(status_code=404, detail="Thread not found")
    db.delete(thread)
    db.commit()
    return {"detail": "Thread deleted"}
