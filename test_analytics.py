from modules.schema import RoomScene, FurnitureItem
from modules.analytics import calculate_room_analytics


room = RoomScene(
    length=5,
    width=4,
    height=3
)

furniture = [
    FurnitureItem(
        category="bed",
        width=2,
        depth=1.8,
        height=0.5,
        x=-1,
        y=0.5
    ),
    FurnitureItem(
        category="table",
        width=1.2,
        depth=0.7,
        height=0.75,
        x=1,
        y=0
    )
]

results = calculate_room_analytics(room, furniture)

print(results)