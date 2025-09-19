# services/message_service.py
from sqlalchemy.orm import Session, selectinload
from backend.app.models.message import Message
from backend.app.schemas.message import MessageCreate, MessageResponse
from backend.app.schemas.kafka import produce_event


# 🔹 Recursive helper → convert SQLAlchemy message + children into Pydantic
def build_message_tree(msg, db: Session):
    # Requery replies (safe, always list)
    replies = db.query(Message).filter(Message.parent_id == msg.id).all()
    
    # Ensure iterable (in case of any model quirks)
    if not isinstance(replies, (list, tuple)):
        replies = [replies] if replies is not None else []
    
    return {
        "id": msg.id,
        "content": msg.content,
        "thread_id": msg.thread_id,
        "user_id": msg.user_id,
        "created_at": msg.created_at,
        # ... other fields
        "replies": [build_message_tree(reply, db) for reply in replies],
    }


# 🔹 Create a new message (parent_id optional → supports nested replies)
def create_message(db: Session, message: MessageCreate) -> MessageResponse:
    db_message = Message(
        content=message.content,
        user_id=message.user_id,      
        thread_id=message.thread_id,
        parent_id=message.parent_id,
    )
    db.add(db_message)
    db.commit()
    db.refresh(db_message)

    # Save event into outbox (for Kafka or async processing)
    produce_event(db, "messages", {
        "id": db_message.id,
        "content": db_message.content,
        "thread_id": db_message.thread_id,
        "parent_id": db_message.parent_id,
        "user_id": db_message.user_id,
    })

    return build_message_tree(db_message, db)


# 🔹 Get all top-level messages in a thread (with nested replies)
def get_messages_by_thread(db: Session, thread_id: int) -> list[MessageResponse]:
    top_level = (
        db.query(Message)
        .options(selectinload(Message.replies))
        .filter(Message.thread_id == thread_id, Message.parent_id == None)
        .all()
    )
    return [build_message_tree(msg, db) for msg in top_level]


# 🔹 Get a single message (with nested replies)
def get_message_by_id(db: Session, message_id: int) -> MessageResponse | None:
    msg = db.query(Message).filter(Message.id == message_id).first()
    return build_message_tree(msg, db) if msg else None


# 🔹 Get direct replies only
def get_replies(db: Session, message_id: int) -> list[MessageResponse]:
    replies = db.query(Message).filter(Message.parent_id == message_id).all()
    return [build_message_tree(reply, db) for reply in replies]
