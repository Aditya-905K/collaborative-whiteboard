from backend import database
from backend.models import Stroke


def handle(room, client, message):
    """Apply one client message. Returns what to broadcast, or None."""
    kind = message.get("type")
    if kind == "stroke":
        stroke = Stroke.model_validate(message.get("stroke")).model_dump()
        if database.add_stroke(room, client, stroke):
            return {"type": "stroke", "stroke": stroke}
    elif kind == "undo":
        stroke_id = database.undo_stroke(room, client)
        if stroke_id:
            return {"type": "remove", "id": stroke_id}
    elif kind == "clear":
        database.clear_room(room)
        return {"type": "clear"}
    return None
