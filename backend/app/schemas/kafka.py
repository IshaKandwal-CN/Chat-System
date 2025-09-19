# kafka.py
from sqlalchemy.orm import Session
from sqlalchemy import Column, Integer, String, JSON, DateTime, func
from backend.app.db import Base


# Outbox table
class Outbox(Base):
    __tablename__ = "outbox"

    id = Column(Integer, primary_key=True, index=True)
    topic = Column(String, nullable=False)
    payload = Column(JSON, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    processed = Column(Integer, default=0)  # 0 = not sent, 1 = sent


# Producer (saves event into outbox)
def produce_event(db: Session, topic: str, payload: dict):
    event = Outbox(topic=topic, payload=payload)
    db.add(event)
    db.commit()
    db.refresh(event)
    print(f"[OUTBOX] Event stored for topic={topic}: {payload}")
    return event


# Consumer (reads unprocessed events and "sends" them)
def process_outbox(db: Session):
    events = db.query(Outbox).filter(Outbox.processed == 0).all()
    for event in events:
        print(f"[MOCK KAFKA] Sending to {event.topic}: {event.payload}")
        event.processed = 1
        db.add(event)
    db.commit()
    return events
