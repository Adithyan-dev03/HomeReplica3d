
import trimesh

from modules.schema import RoomScene


def create_room_geometry(room: RoomScene) -> dict:
    """
    Generate the basic geometry of a room.

    Coordinate system:
        X = room length (West-East)
        Y = room width (South-North)
        Z = vertical height

    Origin:
        Center of the room floor.
    """

    length = room.length
    width = room.width
    height = room.height
    thickness = room.wall_thickness

    floor_thickness = 0.10

    meshes = {}

    # -------------------------
    # Floor
    # -------------------------
    floor = trimesh.creation.box(
        extents=[length, width, floor_thickness]
    )

    floor.apply_translation(
        [0, 0, -floor_thickness / 2]
    )

    meshes["floor"] = floor

    # -------------------------
    # North Wall (+Y)
    # -------------------------
    north_wall = trimesh.creation.box(
        extents=[length + 2 * thickness, thickness, height]
    )

    north_wall.apply_translation(
        [0, width / 2 + thickness / 2, height / 2]
    )

    meshes["north_wall"] = north_wall

    # -------------------------
    # South Wall (-Y)
    # -------------------------
    south_wall = trimesh.creation.box(
        extents=[length + 2 * thickness, thickness, height]
    )

    south_wall.apply_translation(
        [0, -width / 2 - thickness / 2, height / 2]
    )

    meshes["south_wall"] = south_wall

    # -------------------------
    # East Wall (+X)
    # -------------------------
    east_wall = trimesh.creation.box(
        extents=[thickness, width, height]
    )

    east_wall.apply_translation(
        [length / 2 + thickness / 2, 0, height / 2]
    )

    meshes["east_wall"] = east_wall

    # -------------------------
    # West Wall (-X)
    # -------------------------
    west_wall = trimesh.creation.box(
        extents=[thickness, width, height]
    )

    west_wall.apply_translation(
        [-length / 2 - thickness / 2, 0, height / 2]
    )

    meshes["west_wall"] = west_wall

    return meshes
