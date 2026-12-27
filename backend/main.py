import json
import re
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.staticfiles import StaticFiles

from backend import database
from backend.routes import board, users
from backend.services import drawing_service
from backend.services.room_manager import rooms
from backend.websocket_manager import manager


@asynccontextmanager
async def lifespan(app: FastAPI):
    database.init_db()
    yield


app = FastAPI(title="Collaborative Whiteboard", lifespan=lifespan)
app.include_router(board.router)
app.include_router(users.router)


@app.websocket("/ws/{room}")
async def whiteboard(ws: WebSocket, room: str, name: str = "Guest", client: str = ""):
    room = room.upper()
    if not re.fullmatch(r"[A-Z0-9]{3,12}", room) or not 1 <= len(client) <= 32:
        await ws.close(code=1008)
        return
    await ws.accept()
    manager.add(room, ws)
    rooms.join(room, ws, name[:20])
    try:
        await ws.send_json({"type": "init", "strokes": database.get_strokes(room)})
        await manager.broadcast(room, {"type": "users", "users": rooms.names(room)})
        while True:
            try:
                message = json.loads(await ws.receive_text())
                reply = drawing_service.handle(room, client, message)
            except (ValueError, TypeError, AttributeError):
                continue  # ignore malformed messages
            if reply:
                # the artist already has their own stroke on screen
                skip = ws if reply["type"] == "stroke" else None
                await manager.broadcast(room, reply, skip=skip)
    except WebSocketDisconnect:
        pass
    finally:
        manager.remove(room, ws)
        rooms.leave(room, ws)
        await manager.broadcast(room, {"type": "users", "users": rooms.names(room)})


# Must be last, or it would swallow the routes above
app.mount("/", StaticFiles(directory=Path(__file__).parent.parent / "frontend", html=True))
