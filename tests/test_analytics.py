from modules.schema import RoomScene, FurnitureItem
from modules.analytics import calculate_room_analytics
from modules.analytics import calculate_furniture_counts

def test_room_analytics():
    room = RoomScene(
        length=5,
        width=4,
        height=3
    )

    furniture = [
        FurnitureItem(
            category="bed",
            width=2,
            depth=1.5,
            height=0.5,
            x=-1,
            y=0
        ),
        FurnitureItem(
            category="table",
            width=1.2,
            depth=0.8,
            height=0.75,
            x=1,
            y=0
        ),
        FurnitureItem(
            category="chair",
            width=0.5,
            depth=0.5,
            height=0.9,
            x=1,
            y=1
        )
    ]

    result = calculate_room_analytics(room, furniture)

    assert result["total_area"] == 20.0
    assert result["occupied_area"] > 0
    assert result["free_area"] >= 0
    assert 0 <= result["occupancy_percentage"] <= 100

def test_furniture_counts():
    furniture = [
        FurnitureItem(category="bed", width=2, depth=1.5, height=0.5, x=0, y=0),
        FurnitureItem(category="table", width=1, depth=1, height=0.75, x=1, y=1),
        FurnitureItem(category="chair", width=0.5, depth=0.5, height=0.9, x=1, y=0),
        FurnitureItem(category="chair", width=0.5, depth=0.5, height=0.9, x=2, y=0),
    ]

    result = calculate_furniture_counts(furniture)

    assert result["bed"] == 1
    assert result["table"] == 1
    assert result["chair"] == 2
    assert result["total"] == 4