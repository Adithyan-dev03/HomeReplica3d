
from modules.furniture import create_table

table_meshes = create_table(
    width=1.2,
    depth=0.7,
    height=0.75
)

print("\n--- Table Geometry Test ---")
print("Components generated:", len(table_meshes))

for name, mesh in table_meshes.items():
    print(f"\n{name}")
    print("  Dimensions:", mesh.extents.round(3))
    print("  Volume:", round(mesh.volume, 3))
    print("  Watertight:", mesh.is_watertight)

print("\nTable generation successful!")
