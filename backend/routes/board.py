from fastapi import APIRouter

from backend import database

router = APIRouter(prefix="/api/board")


@router.get("/{room}")
def get_board(room: str):
    return {"strokes": database.get_strokes(room.upper())}
