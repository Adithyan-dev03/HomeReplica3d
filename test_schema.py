
from modules.schema import (
    RoomScene,
    WallOpening,
    FurnitureItem
)

# Create a door
door = WallOpening(
    opening_type="door",
    wall_side="N",
    offset=1.0,
    width=0.9,
    height=2.1
)

# Create a bed
bed = FurnitureItem(
    category="bed",
    width=2.0,
    depth=1.8,
    height=0.5,
    x=0,
    y=0,
    rotation_deg=0,
    color="#8B4513"
)

# Create a room
room = RoomScene(
    room_name="Master Bedroom",
    length=5,
    width=4,
    height=3,
    openings=[door],
    furniture=[bed]
)

# Display the room data
print("Room created successfully!")
print(room.model_dump())
