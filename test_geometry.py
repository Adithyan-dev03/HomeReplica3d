
from modules.schema import RoomScene
from modules.geometry_engine import create_room_geometry


# Create a sample room
room = RoomScene(
    room_name="Test Room",
    length=5.0,
    width=4.0,
    height=3.0,
    wall_thickness=0.15
)

# Generate the geometry
meshes = create_room_geometry(room)

print("\n--- Room Geometry Test ---")
print("Room:", room.room_name)
print("Meshes generated:", len(meshes))

# Inspect each mesh
for name, mesh in meshes.items():
    print(f"\n{name}")
    print("  Volume:", round(mesh.volume, 3), "m³")
    print("  Dimensions:", mesh.extents.round(3))
    print("  Center:", mesh.centroid.round(3))
    print("  Watertight:", mesh.is_watertight)

print("\nGeometry generation successful!")
