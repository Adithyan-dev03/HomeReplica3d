
from modules.schema import RoomScene, FurnitureItem
from modules.collision import validate_layout

room = RoomScene(
    room_name="Test Room",
    length=5.0,
    width=4.0,
    height=3.0
)

# ---------------------------------
# Test 1: Valid furniture layout
# ---------------------------------

valid_furniture = [
    FurnitureItem(
        category="bed",
        width=2.0,
        depth=1.8,
        height=0.5,
        x=-1.2,
        y=0.5
    ),
    FurnitureItem(
        category="table",
        width=1.2,
        depth=0.7,
        height=0.75,
        x=1.0,
        y=0.3
    ),
    FurnitureItem(
        category="chair",
        width=0.45,
        depth=0.45,
        height=0.9,
        x=1.0,
        y=1.1
    )
]

print("\n========== VALID LAYOUT ==========")

result = validate_layout(room, valid_furniture)

print(result)


# ---------------------------------
# Test 2: Invalid furniture layout
# ---------------------------------

invalid_furniture = [
    FurnitureItem(
        category="bed",
        width=2.0,
        depth=1.8,
        height=0.5,
        x=0.0,
        y=0.0
    ),
    FurnitureItem(
        category="table",
        width=1.2,
        depth=0.7,
        height=0.75,
        x=0.3,
        y=0.2
    ),
    FurnitureItem(
        category="chair",
        width=0.45,
        depth=0.45,
        height=0.9,
        x=2.5,
        y=1.5
    )
]

print("\n========== INVALID LAYOUT ==========")

result = validate_layout(room, invalid_furniture)

print(result)
