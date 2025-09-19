from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from backend.app.db import get_db
from backend.app.schemas.kafka import process_outbox

router = APIRouter(prefix="/outbox", tags=["outbox"])

@router.post("/process")
def process(db: Session = Depends(get_db)):
    return process_outbox(db)
