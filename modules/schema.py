
from typing import Literal
from pydantic import BaseModel, Field


# --------------------------------------------------
# 1. WALL OPENING MODEL
# Represents doors and windows
# --------------------------------------------------

class WallOpening(BaseModel):

    opening_type: Literal["door", "window"]

    wall_side: Literal["N", "S", "E", "W"]

    # Distance from the beginning of the wall
    offset: float = Field(ge=0)

    width: float = Field(gt=0)

    height: float = Field(gt=0)

    # Distance between floor and bottom of opening
    sill_height: float = Field(default=0, ge=0)


# --------------------------------------------------
# 2. FURNITURE MODEL
# Represents individual furniture objects
# --------------------------------------------------

class FurnitureItem(BaseModel):

    category: Literal[
    "bed",
    "table",
    "wardrobe",
    "sofa",
    "chair",
    "cabinet"
]

    width: float = Field(gt=0)

    depth: float = Field(gt=0)

    height: float = Field(gt=0)

    # Position relative to room centre
    x: float

    y: float

    # Rotation around the Z axis
    rotation_deg: float = 0

    # Hexadecimal colour
    color: str = "#808080"


# --------------------------------------------------
# 3. ROOM SCENE MODEL
# Represents the complete room
# --------------------------------------------------

class RoomScene(BaseModel):

    room_name: str = "My Room"

    # Room dimensions in metres
    length: float = Field(gt=0)

    width: float = Field(gt=0)

    height: float = Field(gt=0)

    wall_thickness: float = Field(
        default=0.15,
        gt=0
    )

    floor_color: str = "#D3C3A5"

    wall_color: str = "#F0F0F0"

    # Multiple doors and windows
    openings: list[WallOpening] = Field(
        default_factory=list
    )

    # Multiple furniture objects
    furniture: list[FurnitureItem] = Field(
        default_factory=list
    )
