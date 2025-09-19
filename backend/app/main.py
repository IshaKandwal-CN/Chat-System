from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.app.routers import user, thread, message, ws_chat
from backend.app.routers import outbox

app = FastAPI()

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://localhost:5174",
        "http://127.0.0.1:5173",
        "http://127.0.0.1:5174",
    ],  # Allow frontend origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(user.router)
app.include_router(thread.router)
app.include_router(message.router)
app.include_router(ws_chat.router)
app.include_router(outbox.router)
