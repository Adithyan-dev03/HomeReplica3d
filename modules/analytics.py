from shapely.ops import unary_union
from shapely.geometry import box
from collections import Counter


from modules.collision import get_furniture_footprint


def calculate_room_analytics(room, furniture):

    # Total room floor area
    room_floor = box(
        -room.length / 2,
        -room.width / 2,
        room.length / 2,
        room.width / 2
    )

    total_area = room_floor.area

    # Get furniture footprints
    footprints = [
        get_furniture_footprint(item)
        for item in furniture
    ]

    # Combine footprints to avoid double-counting overlapping furniture
    if footprints:
        furniture_union = unary_union(footprints)
        occupied_area = furniture_union.intersection(room_floor).area
    else:
        occupied_area = 0.0

    # Calculate free floor area
    free_area = total_area - occupied_area

    # Calculate occupancy percentage
    occupancy_percentage = (
        (occupied_area / total_area) * 100
        if total_area > 0
        else 0
    )

    return {
        "total_area": total_area,
        "occupied_area": occupied_area,
        "free_area": free_area,
        "occupancy_percentage": occupancy_percentage
    }

def calculate_furniture_counts(furniture):
    counts = Counter(item.category for item in furniture)

    result = dict(counts)
    result["total"] = len(furniture)

    return result
def calculate_category_areas(room, furniture):
    room_floor = box(
        -room.length / 2,
        -room.width / 2,
        room.length / 2,
        room.width / 2
    )

    categories = {}

    for item in furniture:
        footprint = get_furniture_footprint(item)
        clipped_footprint = footprint.intersection(room_floor)

        if item.category not in categories:
            categories[item.category] = []

        categories[item.category].append(clipped_footprint)

    category_areas = {}

    for category, footprints in categories.items():
        combined_footprint = unary_union(footprints)
        category_areas[category] = combined_footprint.area

    return category_areas

def calculate_boundary_score(validation):
    boundary_violations = validation["boundary_violations"]

    score = 100 - (len(boundary_violations) * 20)

    return max(0, score)

def calculate_collision_score(validation):
    collisions = validation["collisions"]

    score = 100 - (len(collisions) * 25)

    return max(0, score)

def calculate_walkability_score(walkability):
    score = walkability["walkability_percentage"]

    return round(max(0, min(100, score)), 2)

def calculate_utilization_score(analytics):
    occupancy = analytics["occupancy_percentage"]

    if 30 <= occupancy <= 60:
        score = 100
    elif 20 <= occupancy < 30 or 60 < occupancy <= 70:
        score = 80
    elif 10 <= occupancy < 20 or 70 < occupancy <= 80:
        score = 60
    elif 0 <= occupancy < 10 or 80 < occupancy < 90:
        score = 30
    else:
        score = 0

    return score

def calculate_layout_score(
    boundary_score,
    collision_score,
    walkability_score,
    utilization_score
):
    overall_score = (
        boundary_score * 0.20
        + collision_score * 0.30
        + walkability_score * 0.30
        + utilization_score * 0.20
    )

    return round(overall_score, 2)

def get_layout_rating(score):
    if score < 40:
        return "Poor"
    elif score < 60:
        return "Fair"
    elif score < 80:
        return "Good"
    else:
        return "Excellent"