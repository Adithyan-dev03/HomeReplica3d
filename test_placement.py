
from modules.furniture import create_table
from modules.placement import place_furniture

# Generate a table at its original position
table = create_table(
    width=1.2,
    depth=0.7,
    height=0.75
)

# Place the table in the room
placed_table = place_furniture(
    meshes=table,
    x=1.0,
    y=0.5,
    rotation_deg=45
)

print("\n--- Furniture Placement Test ---")

for name, mesh in placed_table.items():
    print(f"\n{name}")
    print("  Position:", mesh.centroid.round(3))
    print("  Dimensions:", mesh.extents.round(3))
    print("  Watertight:", mesh.is_watertight)

print("\nFurniture placement successful!")
