from sqlalchemy.orm import Session, selectinload
from backend.app.models.thread import Thread
from backend.app.schemas.thread import ThreadCreate, ThreadResponse
from backend.app.services.message_service import build_message_tree

def create_thread(db: Session, thread: ThreadCreate):
    db_thread = Thread(title=thread.title)
    db.add(db_thread)
    db.commit()
    db.refresh(db_thread)
    return db_thread

def get_all_threads(db: Session):
    threads = db.query(Thread).options(selectinload(Thread.messages)).all()
    result = []
    for thread in threads:
        messages = [build_message_tree(msg, db) for msg in thread.messages]
        result.append(ThreadResponse(
            id=thread.id,
            title=thread.title,
            messages=messages
        ))
    return result

def get_thread_by_id(db: Session, thread_id: int):
    thread = db.query(Thread).options(selectinload(Thread.messages)).filter(Thread.id == thread_id).first()
    if not thread:
        return None
    messages = [build_message_tree(msg, db) for msg in thread.messages]
    return ThreadResponse(
        id=thread.id,
        title=thread.title,
        messages=messages
    )
