# Frontend-Backend Integration TODO

## Current Status
- Backend: FastAPI with endpoints for users, threads, messages, and websockets
- Frontend: React app with hardcoded chat UI

## Tasks
- [x] Create API utility functions for backend communication
- [x] Update App.jsx to fetch threads from backend (GET /threads)
- [x] Update App.jsx to fetch messages for selected thread (GET /threads/{thread_id}/messages)
- [x] Implement sending messages to backend (POST /messages)
- [x] Handle loading states and errors
- [x] Update UI to work with real backend data
- [ ] Test the integration

## Completed
- [x] Analyze backend API structure and schemas
- [x] Understand frontend current state
- [x] Create integration plan
