# backend/app/routers/ws_chat.py
from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from typing import Dict, List
from backend.app.db.session import SessionLocal
from backend.app.services.message_service import create_message
from backend.app.schemas.message import MessageCreate
from backend.app.models.user import User
import json

router = APIRouter()

thread_clients: Dict[int, List[WebSocket]] = {}
usernames: Dict[WebSocket, str] = {}
user_ids: Dict[WebSocket, int] = {}   # ✅ store user_id per connection


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


async def safe_broadcast(clients: List[WebSocket], message: str):
    for client in list(clients):
        try:
            await client.send_text(message)
        except Exception:
            try:
                clients.remove(client)
                usernames.pop(client, None)
                user_ids.pop(client, None)
            except Exception:
                pass


@router.websocket("/ws/chat/{thread_id}")
async def websocket_endpoint(websocket: WebSocket, thread_id: int):
    await websocket.accept()

    # --- Handle init ---
    init_data = await websocket.receive_text()
    try:
        init_json = json.loads(init_data)
        username = init_json.get("username", "Anonymous")
    except Exception:
        username = "Anonymous"

    db = next(get_db())
    # find/create user by username
    user = db.query(User).filter(User.username == username).first()
    if not user:
        user = User(username=username, email=f"{username}@example.com")
        db.add(user)
        db.commit()
        db.refresh(user)
    user_id = user.id
    db.close()

    # --- Register connection ---
    if thread_id not in thread_clients:
        thread_clients[thread_id] = []
    thread_clients[thread_id].append(websocket)
    usernames[websocket] = username
    user_ids[websocket] = user_id   # ✅ keep user_id

    # notify join
    join_msg = f"*** {username} has joined the chat ***"
    await safe_broadcast(thread_clients[thread_id], join_msg)

    try:
        while True:
            data = await websocket.receive_text()

            db = next(get_db())
            try:
                msg_create = MessageCreate(
                    content=data,
                    thread_id=thread_id,
                    user_id=user_ids[websocket]  # ✅ real user
                )
                create_message(db, msg_create)
            finally:
                db.close()

            await safe_broadcast(thread_clients[thread_id], f"{username}: {data}")

    except WebSocketDisconnect:
        if websocket in thread_clients.get(thread_id, []):
            thread_clients[thread_id].remove(websocket)
        left_username = usernames.pop(websocket, "Anonymous")
        user_ids.pop(websocket, None)

        await safe_broadcast(thread_clients.get(thread_id, []),
                             f"*** {left_username} has left the chat ***")

        if thread_id in thread_clients and not thread_clients[thread_id]:
            del thread_clients[thread_id]
