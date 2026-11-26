
from modules.furniture import create_bed

bed_meshes = create_bed(
    width=2.0,
    depth=1.8,
    height=0.5
)

print("\n--- Bed Geometry Test ---")
print("Components generated:", len(bed_meshes))

for name, mesh in bed_meshes.items():
    print(f"\n{name}")
    print("  Dimensions:", mesh.extents.round(3))
    print("  Volume:", round(mesh.volume, 3))
    print("  Watertight:", mesh.is_watertight)

print("\nBed generation successful!")
