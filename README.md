# 🎨 Collaborative Whiteboard

A shared drawing board in the browser. Join a room, draw, and your friends in the same room see it.

Built with **FastAPI**, **WebSockets**, **SQLite** and plain **HTML, CSS and JavaScript**.

## Screenshots

**Home screen**

![Home screen](docs/images/home.png)

**Two people in one room**

| Asha’s screen | Ravi’s screen |
|---|---|
| ![Asha](docs/images/drawing-user1.png) | ![Ravi](docs/images/drawing-user2.png) |

## Features
- Pen, line, rectangle and eraser
- Colour picker and brush size (1–40)
- Rooms with a shareable link (`?room=DEMO1`)
- List of who is in the room
- Undo your own latest stroke, or clear the board for everyone
- Drawings are saved in SQLite

## Run
```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn backend.main:app --reload
```
Open http://127.0.0.1:8000 in two tabs, enter a name and the same room code (3–12 letters or numbers).
The server also serves the frontend, so do not open `index.html` directly.

Optional: set `DB_PATH` in `.env` to change the database file (default `whiteboard.db`).

## How it works
```mermaid
flowchart LR
    A[Your browser] -- WebSocket --> B[FastAPI server]
    B --> C[(SQLite)]
    B -- broadcast --> D[Others in the room]
```

## Project structure
```text
backend/
  main.py               app, WebSocket endpoint, static files
  database.py           SQLite queries
  models.py             stroke validation
  websocket_manager.py  broadcasting
  routes/               board.py, users.py
  services/             drawing_service.py, room_manager.py
database/schema.sql
frontend/
  index.html
  css/style.css
  js/                   tools.js, canvas.js, websocket.js, room.js
tests/                  conftest.py, test_rooms.py, test_websocket.py
```

## API
| Endpoint | Purpose |
|---|---|
| `WS /ws/{room}?name=…&client=…` | Live drawing |
| `GET /api/board/{room}` | Strokes in a room |
| `GET /api/users/{room}` | Names in a room |

**Client sends:** `stroke`, `undo`, `clear`
**Server sends:** `init`, `stroke`, `remove`, `clear`, `users`

## Test
```bash
python -m pytest
```

## Limits
- Others see a stroke when you release the mouse, not while you draw.
- No login: anyone with the room code can draw, clear or read the board.
- After a page reload you cannot undo your earlier strokes.