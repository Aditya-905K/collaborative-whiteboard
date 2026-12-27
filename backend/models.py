from typing import Literal

from pydantic import BaseModel, Field

Coordinate = tuple[int, int]


class Stroke(BaseModel):
    id: str = Field(min_length=1, max_length=40)
    tool: Literal["pen", "line", "rect", "eraser"]
    color: str = Field(pattern=r"^#[0-9a-fA-F]{6}$")
    size: int = Field(ge=1, le=40)
    points: list[Coordinate] = Field(min_length=1, max_length=5000)
