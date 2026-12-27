CREATE TABLE IF NOT EXISTS strokes (
    seq   INTEGER PRIMARY KEY AUTOINCREMENT,
    id    TEXT NOT NULL,
    room  TEXT NOT NULL,
    owner TEXT NOT NULL,
    data  TEXT NOT NULL,
    UNIQUE (room, id)
);
