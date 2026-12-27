# Collaborative Whiteboard

## Run
    python -m venv .venv
    source .venv/bin/activate      # Windows: .venv\Scripts\activate
    pip install -r requirements.txt
    uvicorn backend.main:app --reload

Open http://127.0.0.1:8000 in two tabs and join the same room code.
The server also serves the frontend, so do not open index.html directly.

## Test
    python -m pytest

## Limits
- Others see a stroke when you release the mouse, not while you draw.
- No login: anyone with the room code can draw or clear the board.
- After a page reload you cannot undo your earlier strokes.
