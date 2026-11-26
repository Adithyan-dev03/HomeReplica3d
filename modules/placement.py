
import trimesh


def place_furniture(meshes, x=0.0, y=0.0, rotation_deg=0.0):
    """
    Place a collection of furniture meshes inside a room.

    Parameters:
        meshes: Dictionary of Trimesh objects
        x: X position in the room
        y: Y position in the room
        rotation_deg: Rotation around the Z axis

    Returns:
        Dictionary of transformed meshes
    """

    placed_meshes = {}

    angle = rotation_deg * (3.141592653589793 / 180)

    rotation_matrix = trimesh.transformations.rotation_matrix(
        angle,
        [0, 0, 1]
    )

    for name, mesh in meshes.items():

        # Create a copy so the original furniture remains unchanged
        placed_mesh = mesh.copy()

        # Rotate around the origin
        placed_mesh.apply_transform(rotation_matrix)

        # Move to the requested room coordinates
        placed_mesh.apply_translation([x, y, 0])

        placed_meshes[name] = placed_mesh

    return placed_meshes
