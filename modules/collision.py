
from shapely.geometry import box
from shapely.affinity import rotate, translate


def get_furniture_footprint(item):
    """
    Generate a 2D footprint for a furniture item,
    accounting for its rotation and position.
    """

    footprint = box(
        -item.width / 2,
        -item.depth / 2,
        item.width / 2,
        item.depth / 2
    )

    # Rotate around the furniture center
    footprint = rotate(
        footprint,
        item.rotation_deg,
        origin=(0, 0),
        use_radians=False
    )

    # Move to its room position
    footprint = translate(
        footprint,
        xoff=item.x,
        yoff=item.y
    )

    return footprint


def check_room_boundaries(room, furniture):
    """
    Check whether furniture lies completely within
    the room's floor boundaries.
    """

    room_boundary = box(
        -room.length / 2,
        -room.width / 2,
        room.length / 2,
        room.width / 2
    )

    violations = []

    for item in furniture:
        footprint = get_furniture_footprint(item)

        if not room_boundary.covers(footprint):
            violations.append({
                "item": item.category,
                "position": (item.x, item.y),
                "message": "Furniture exceeds room boundaries"
            })

    return violations


def check_furniture_collisions(furniture):
    """
    Check overlapping furniture footprints.
    """

    collisions = []

    for i in range(len(furniture)):
        for j in range(i + 1, len(furniture)):

            item_a = furniture[i]
            item_b = furniture[j]

            footprint_a = get_furniture_footprint(item_a)
            footprint_b = get_furniture_footprint(item_b)

            intersection = footprint_a.intersection(footprint_b)

            # Ignore edge-touching objects.
            if intersection.area > 1e-6:
                collisions.append({
                    "item_a": item_a.category,
                    "item_b": item_b.category,
                    "overlap_area": round(intersection.area, 4),
                    "message": "Furniture collision detected"
                })

    return collisions


def validate_layout(room, furniture):
    """
    Run all spatial validation checks.
    """

    boundary_violations = check_room_boundaries(
        room, furniture
    )

    collisions = check_furniture_collisions(
        furniture
    )

    return {
        "boundary_violations": boundary_violations,
        "collisions": collisions,
        "valid": not boundary_violations and not collisions
    }
