from fastapi import APIRouter

from backend.services.room_manager import rooms

router = APIRouter(prefix="/api/users")


@router.get("/{room}")
def get_users(room: str):
    return {"users": rooms.names(room.upper())}
