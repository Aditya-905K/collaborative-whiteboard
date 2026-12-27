from backend.services.room_manager import RoomManager


def test_join_and_leave():
    rooms = RoomManager()
    rooms.join("ABC", 1, "Asha")
    assert rooms.names("ABC") == ["Asha"]
    rooms.leave("ABC", 1)
    assert rooms.names("ABC") == []
