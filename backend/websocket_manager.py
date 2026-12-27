from collections import defaultdict


class ConnectionManager:
    """Keeps track of open sockets and sends messages to them."""

    def __init__(self):
        self.sockets = defaultdict(set)

    def add(self, room, ws):
        self.sockets[room].add(ws)

    def remove(self, room, ws):
        self.sockets[room].discard(ws)

    async def broadcast(self, room, message, skip=None):
        for ws in list(self.sockets[room]):
            if ws is skip:
                continue
            try:
                await ws.send_json(message)
            except Exception:  # a dead socket must not stop the others
                self.remove(room, ws)


manager = ConnectionManager()
