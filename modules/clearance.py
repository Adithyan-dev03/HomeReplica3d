
from shapely.geometry import box
from shapely.ops import unary_union

from modules.collision import get_furniture_footprint


def analyze_walkability(room, furniture, clearance=0.6):
    """
    Analyze remaining floor space after accounting for
    furniture clearance zones.

    clearance: distance in metres around each furniture item.
    """

    # 1. Create the room's interior floor boundary
    room_floor = box(
        -room.length / 2,
        -room.width / 2,
        room.length / 2,
        room.width / 2
    )

    # 2. Generate clearance zones around furniture
    clearance_zones = []

    for item in furniture:
        footprint = get_furniture_footprint(item)

        # Expand furniture footprint by clearance
        expanded_footprint = footprint.buffer(clearance)

        # Restrict the zone to the room boundary
        clipped_zone = expanded_footprint.intersection(room_floor)

        clearance_zones.append(clipped_zone)

    # 3. Merge all clearance zones
    if clearance_zones:
        occupied_clearance = unary_union(clearance_zones)
    else:
        occupied_clearance = None

    # 4. Calculate remaining floor area
    if occupied_clearance is not None:
        walkable_space = room_floor.difference(occupied_clearance)
    else:
        walkable_space = room_floor

    # 5. Calculate metrics
    total_area = room_floor.area
    walkable_area = walkable_space.area

    clearance_area = total_area - walkable_area

    walkability_percentage = (
        (walkable_area / total_area) * 100
        if total_area > 0
        else 0
    )

    return {
        "total_area": total_area,
        "clearance_area": clearance_area,
        "walkable_area": walkable_area,
        "walkability_percentage": walkability_percentage,
        "walkable_geometry": walkable_space
    }
