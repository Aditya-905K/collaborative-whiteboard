class RoomManager:
    """Keeps track of who is in each room."""

    def __init__(self):
        self.members = {}

    def join(self, room, key, name):
        self.members.setdefault(room, {})[key] = name

    def leave(self, room, key):
        self.members.get(room, {}).pop(key, None)
        if not self.members.get(room):
            self.members.pop(room, None)

    def names(self, room):
        return list(self.members.get(room, {}).values())


rooms = RoomManager()
