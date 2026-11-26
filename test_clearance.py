
from modules.schema import RoomScene, FurnitureItem
from modules.clearance import analyze_walkability


room = RoomScene(
    room_name="Clearance Test Room",
    length=5.0,
    width=4.0,
    height=3.0
)

furniture = [
    FurnitureItem(
        category="bed",
        width=2.0,
        depth=1.8,
        height=0.5,
        x=-1.25,
        y=0.7
    ),
    FurnitureItem(
        category="table",
        width=1.2,
        depth=0.7,
        height=0.75,
        x=1.1,
        y=0.3
    ),
    FurnitureItem(
        category="chair",
        width=0.45,
        depth=0.45,
        height=0.9,
        x=1.1,
        y=1.1
    )
]

result = analyze_walkability(
    room,
    furniture,
    clearance=0.6
)

print("\n--- Walkability Report ---")

print(f"Total Room Area: {result['total_area']:.2f} m²")

print(
    f"Clearance Zone Area: "
    f"{result['clearance_area']:.2f} m²"
)

print(
    f"Remaining Walkable Area: "
    f"{result['walkable_area']:.2f} m²"
)

print(
    f"Walkability Percentage: "
    f"{result['walkability_percentage']:.2f}%"
)
