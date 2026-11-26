
from modules.furniture import create_chair

chair_meshes = create_chair(
    width=0.45,
    depth=0.45,
    height=0.9
)

print("\n--- Chair Geometry Test ---")
print("Components generated:", len(chair_meshes))

for name, mesh in chair_meshes.items():
    print(f"\n{name}")
    print("  Dimensions:", mesh.extents.round(3))
    print("  Volume:", round(mesh.volume, 3))
    print("  Watertight:", mesh.is_watertight)

print("\nChair generation successful!")
