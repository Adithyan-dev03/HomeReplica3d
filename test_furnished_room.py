
import streamlit as st
import plotly.graph_objects as go

from modules.schema import RoomScene, FurnitureItem
from modules.geometry_engine import create_room_geometry
from modules.furniture import create_bed, create_table, create_chair, create_sofa, create_wardrobe, create_cabinet
from modules.placement import place_furniture
from modules.collision import validate_layout
from modules.clearance import analyze_walkability
from shapely.ops import triangulate
import numpy as np
from shapely.geometry import box
from modules.analytics import (
    calculate_room_analytics,
    calculate_category_areas,
    calculate_furniture_counts,
    calculate_boundary_score,
    calculate_collision_score,
    calculate_walkability_score,
    calculate_utilization_score,
    calculate_layout_score,
    get_layout_rating
)

def geometry_to_mesh_trace(geometry, color, name, z=0.02, opacity=0.45):
    vertices = []
    faces = []

    if geometry.is_empty:
        return None

    polygons = (
        list(geometry.geoms)
        if geometry.geom_type == "MultiPolygon"
        else [geometry]
    )

    for polygon in polygons:
        triangles = triangulate(polygon)

        for triangle in triangles:
            # Exclude triangles outside the polygon
            if not polygon.covers(triangle):
                continue

            coords = list(triangle.exterior.coords)[:-1]

            start = len(vertices)

            for x, y in coords:
                vertices.append([x, y, z])

            faces.append([start, start + 1, start + 2])

    if not faces:
        return None

    vertices = np.array(vertices)
    faces = np.array(faces)

    return go.Mesh3d(
        x=vertices[:, 0],
        y=vertices[:, 1],
        z=vertices[:, 2],
        i=faces[:, 0],
        j=faces[:, 1],
        k=faces[:, 2],
        color=color,
        opacity=opacity,
        name=name,
        showlegend=True
    )

st.set_page_config(
    page_title="RoomReplica3D - Furnished Room",
    layout="wide"
)

st.title("RoomReplica3D")
st.subheader("Interactive Furnished Room")

# --------------------------------------------------
# 1. Create room
# --------------------------------------------------

room = RoomScene(
    room_name="Demo Bedroom",
    length=5.0,
    width=4.0,
    height=3.0,
    wall_thickness=0.15,
    floor_color="#CDBB9A",
    wall_color="#EEEEEE"
)

room_meshes = create_room_geometry(room)

# --------------------------------------------------
# 2. Generate furniture
# --------------------------------------------------

bed = create_bed(width=2.0, depth=1.8, height=0.5)
table = create_table(width=1.2, depth=0.7, height=0.75)
chair = create_chair(width=0.45, depth=0.45, height=0.9)
sofa = create_sofa(width=2.0, depth=0.9, height=0.85)
wardrobe = create_wardrobe(width=1.2, depth=0.6, height=2.0)
cabinet = create_cabinet(width=1.0, depth=0.5, height=0.9)
# --------------------------------------------------
# 3. Layout presets
# --------------------------------------------------


LAYOUTS = {
    "Bedroom Layout": {
        "bed": (-1.25, 0.7, 0),
        "table": (1.1, 0.3, 0),
        "chair": (1.1, 1.1, 0),
        "sofa": (0.0, -1.3, 0),
        "wardrobe": (1.5, -1.2, 0),
        "cabinet": (-1.6, -1.2, 0)
    },

    "Study Layout": {
        "bed": (-1.2, -0.7, 0),
        "table": (1.0, 0.5, 0),
        "chair": (1.0, 1.2, 0),
        "sofa": (-0.5, 1.3, 0),
        "wardrobe": (1.5, -1.2, 0),
        "cabinet": (-1.6, -1.2, 0)
    },

    "Open Layout": {
        "bed": (-1.4, 0.7, 0),
        "table": (0.8, -0.4, 45),
        "chair": (1.5, -0.4, 45),
        "sofa": (-0.5, -1.2, 0),
        "wardrobe": (1.5, -1.2, 0),
        "cabinet": (-1.6, -1.2, 0)
    }
}

# --------------------------------------------------
# 4. Sidebar controls
# --------------------------------------------------

st.sidebar.header("Furniture Controls")


def apply_layout(layout_name):
    layout = LAYOUTS[layout_name]

    st.session_state.bed_x, st.session_state.bed_y, st.session_state.bed_rotation = layout["bed"]

    st.session_state.table_x, st.session_state.table_y, st.session_state.table_rotation = layout["table"]

    st.session_state.chair_x, st.session_state.chair_y, st.session_state.chair_rotation = layout["chair"]

    st.session_state.sofa_x, st.session_state.sofa_y, st.session_state.sofa_rotation = layout["sofa"]

    st.session_state.wardrobe_x, st.session_state.wardrobe_y, st.session_state.wardrobe_rotation = layout["wardrobe"]

    st.session_state.cabinet_x, st.session_state.cabinet_y, st.session_state.cabinet_rotation = layout["cabinet"]



def reset_layout():
    apply_layout(st.session_state.layout_preset)

    # Restore all furniture items
    st.session_state.active_furniture = ALL_FURNITURE.copy()



# Preset selector
st.sidebar.selectbox(
    "Layout Preset",
    list(LAYOUTS.keys()),
    key="layout_preset",
    on_change=lambda: apply_layout(
        st.session_state.layout_preset
    )
)

# Reset button
st.sidebar.button(
    "Reset Layout",
    on_click=reset_layout
)


# --------------------------------------------------
# Dynamic Furniture Editor
# --------------------------------------------------

# Initialize furniture positions from the selected preset
# This runs only when the session-state values do not exist.

furniture_state = {
    "Bed": ("bed_x", "bed_y", "bed_rotation"),
    "Table": ("table_x", "table_y", "table_rotation"),
    "Chair": ("chair_x", "chair_y", "chair_rotation"),
    "Sofa": ("sofa_x", "sofa_y", "sofa_rotation"),
    "Wardrobe": ("wardrobe_x", "wardrobe_y", "wardrobe_rotation"),
    "Cabinet": ("cabinet_x", "cabinet_y", "cabinet_rotation")
}

furniture_categories = {
    "Bed": "bed",
    "Table": "table",
    "Chair": "chair",
    "Sofa": "sofa",
    "Wardrobe": "wardrobe",
    "Cabinet": "cabinet"
}

current_layout = LAYOUTS[st.session_state.layout_preset]

for furniture_name, keys in furniture_state.items():
    category = furniture_categories[furniture_name]
    position = current_layout[category]

    for index, key in enumerate(keys):
        if key not in st.session_state:
            st.session_state[key] = position[index]

# Retrieve all furniture positions for the existing placement code

bed_x = st.session_state.bed_x
bed_y = st.session_state.bed_y
bed_rotation = st.session_state.bed_rotation

table_x = st.session_state.table_x
table_y = st.session_state.table_y
table_rotation = st.session_state.table_rotation

chair_x = st.session_state.chair_x
chair_y = st.session_state.chair_y
chair_rotation = st.session_state.chair_rotation

sofa_x = st.session_state.sofa_x
sofa_y = st.session_state.sofa_y
sofa_rotation = st.session_state.sofa_rotation

wardrobe_x = st.session_state.wardrobe_x
wardrobe_y = st.session_state.wardrobe_y
wardrobe_rotation = st.session_state.wardrobe_rotation

cabinet_x = st.session_state.cabinet_x
cabinet_y = st.session_state.cabinet_y
cabinet_rotation = st.session_state.cabinet_rotation


# --------------------------------------------------
# Furniture Add / Remove Management
# --------------------------------------------------

ALL_FURNITURE = [
    "Bed",
    "Table",
    "Chair",
    "Sofa",
    "Wardrobe",
    "Cabinet"
]

# Initially, all six furniture items are available in the room.
if "active_furniture" not in st.session_state:
    st.session_state.active_furniture = ALL_FURNITURE.copy()


# --------------------------------------------------
# Furniture Instance Storage
# --------------------------------------------------

# Each furniture object will have its own ID,
# category, dimensions, position and rotation.

FURNITURE_DEFAULTS = {
    "Bed": {
        "category": "bed",
        "width": 2.0,
        "depth": 1.8,
        "height": 0.5
    },
    "Table": {
        "category": "table",
        "width": 1.2,
        "depth": 0.7,
        "height": 0.75
    },
    "Chair": {
        "category": "chair",
        "width": 0.45,
        "depth": 0.45,
        "height": 0.9
    },
    "Sofa": {
        "category": "sofa",
        "width": 2.0,
        "depth": 0.9,
        "height": 0.85
    },
    "Wardrobe": {
        "category": "wardrobe",
        "width": 1.2,
        "depth": 0.6,
        "height": 2.0
    },
    "Cabinet": {
        "category": "cabinet",
        "width": 1.0,
        "depth": 0.5,
        "height": 0.9
    }
}

# Create the initial instance list only once per session.
if "furniture_instances" not in st.session_state:

    furniture_instances = []

    for furniture_name in st.session_state.active_furniture:

        details = FURNITURE_DEFAULTS[furniture_name]

        x_key, y_key, rotation_key = furniture_state[furniture_name]

        furniture_instances.append({
            "id": f"{details['category']}_1",
            "name": furniture_name,
            "category": details["category"],
            "width": details["width"],
            "depth": details["depth"],
            "height": details["height"],
            "x": st.session_state[x_key],
            "y": st.session_state[y_key],
            "rotation_deg": st.session_state[rotation_key]
        })

    st.session_state.furniture_instances = furniture_instances

# --------------------------------------------------
# Instance-Based Furniture Editor
# --------------------------------------------------

st.sidebar.divider()
st.sidebar.subheader("Furniture Editor")

# Only show instances belonging to active furniture categories.
active_instances = [
    item
    for item in st.session_state.furniture_instances
    if item["name"] in st.session_state.active_furniture
]

if active_instances:

    instance_options = {
        item["id"]: f'{item["id"]} — {item["name"]}'
        for item in active_instances
    }

    # Ensure the selected instance is still available.
    if (
        "selected_instance_id" not in st.session_state
        or st.session_state.selected_instance_id not in instance_options
    ):
        st.session_state.selected_instance_id = active_instances[0]["id"]

    selected_instance_id = st.sidebar.selectbox(
        "Select Furniture Instance",
        options=list(instance_options.keys()),
        format_func=lambda item_id: instance_options[item_id],
        key="selected_instance_id"
    )

    selected_instance = next(
        item for item in active_instances
        if item["id"] == selected_instance_id
    )

   
    # Give every furniture instance independent position keys.
    x_key = f"{selected_instance_id}_x"
    y_key = f"{selected_instance_id}_y"
    rotation_key = f"{selected_instance_id}_rotation"

    if x_key not in st.session_state:
        st.session_state[x_key] = selected_instance["x"]

    if y_key not in st.session_state:
        st.session_state[y_key] = selected_instance["y"]

    if rotation_key not in st.session_state:
        st.session_state[rotation_key] = selected_instance["rotation_deg"]

    st.sidebar.markdown(
        f"Editing: **{selected_instance_id}**"
    )

    st.sidebar.slider(
        "X Position",
        -2.5,
        2.5,
        key=x_key,
        step=0.1
    )

    st.sidebar.slider(
        "Y Position",
        -2.0,
        2.0,
        key=y_key,
        step=0.1
    )

    st.sidebar.slider(
        "Rotation",
        0,
        360,
        key=rotation_key,
        step=15
    )

    # Save the selected instance's edited values.
    selected_instance["x"] = st.session_state[x_key]
    selected_instance["y"] = st.session_state[y_key]
    selected_instance["rotation_deg"] = st.session_state[rotation_key]


else:
    st.sidebar.info("There are no active furniture instances to edit.")

# --------------------------------------------------
# Add Multiple Furniture Instances
# --------------------------------------------------

st.sidebar.divider()
st.sidebar.subheader("Add Another Furniture Item")

if st.session_state.active_furniture:

    duplicate_category = st.sidebar.selectbox(
        "Select furniture category",
        st.session_state.active_furniture,
        key="duplicate_category"
    )

    if st.sidebar.button("Add Another Instance"):

        details = FURNITURE_DEFAULTS[duplicate_category]

        category = details["category"]

        # Find existing instances of this category
        existing = [
            item for item in st.session_state.furniture_instances
            if item["category"] == category
        ]

        # Generate a unique ID
        existing_numbers = [
            int(item["id"].split("_")[-1])
            for item in existing
        ]

        next_number = max(existing_numbers, default=0) + 1

        # Place the new item at a slightly different position
        offsets = [
            (0.7, 0.0),
            (0.0, -0.7),
            (-0.7, 0.0),
            (0.0, 0.7)
        ]

        offset_x, offset_y = offsets[(next_number - 2) % len(offsets)]

        base_item = existing[0]

        new_instance = {
            "id": f"{category}_{next_number}",
            "name": duplicate_category,
            "category": category,
            "width": details["width"],
            "depth": details["depth"],
            "height": details["height"],
            "x": base_item["x"] + offset_x,
            "y": base_item["y"] + offset_y,
            "rotation_deg": base_item["rotation_deg"]
        }

        st.session_state.furniture_instances.append(new_instance)

        st.rerun()

else:
    st.sidebar.info("Add furniture to the room first.")


# --------------------------------------------------
# Display Furniture Instances
# --------------------------------------------------

st.sidebar.divider()
st.sidebar.subheader("Furniture Instances")

for item in st.session_state.furniture_instances:

    st.sidebar.write(
        f"**{item['id']}** — {item['name']}"
    )

    st.sidebar.caption(
        f"Position: ({item['x']:.1f}, {item['y']:.1f})"
    )


st.sidebar.divider()
st.sidebar.subheader("Manage Furniture")


# --------------------------------------------------
# Remove Individual Furniture Instances
# --------------------------------------------------

st.sidebar.divider()
st.sidebar.subheader("Remove Furniture Instance")

# Count the number of active instances in each category.
category_counts = {}

for item in st.session_state.furniture_instances:
    if item["name"] in st.session_state.active_furniture:
        category_counts[item["category"]] = (
            category_counts.get(item["category"], 0) + 1
        )

# Only allow removal when another instance of that category remains.
removable_instances = [
    item
    for item in st.session_state.furniture_instances
    if (
        item["name"] in st.session_state.active_furniture
        and category_counts[item["category"]] > 1
    )
]

if removable_instances:

    removable_options = {
        item["id"]: f'{item["id"]} — {item["name"]}'
        for item in removable_instances
    }

    instance_to_remove = st.sidebar.selectbox(
        "Choose instance to remove",
        options=list(removable_options.keys()),
        format_func=lambda item_id: removable_options[item_id],
        key="instance_to_remove"
    )

    if st.sidebar.button("Remove Selected Instance"):

        st.session_state.furniture_instances = [
            item
            for item in st.session_state.furniture_instances
            if item["id"] != instance_to_remove
        ]

        # Clear selection so the editor chooses an available instance.
        st.session_state.pop("selected_instance_id", None)

        st.rerun()

else:
    st.sidebar.info(
        "No removable instances. Each active category must retain "
        "at least one instance."
    )


# Add furniture
available_furniture = [
    item for item in ALL_FURNITURE
    if item not in st.session_state.active_furniture
]

if available_furniture:

    furniture_to_add = st.sidebar.selectbox(
        "Choose furniture to add",
        available_furniture,
        key="furniture_to_add"
    )

    if st.sidebar.button("Add Furniture", key="add_furniture"):
        st.session_state.active_furniture.append(furniture_to_add)
        st.rerun()

else:
    st.sidebar.caption("All furniture items are already in the room.")


# Remove furniture
if st.session_state.active_furniture:

    furniture_to_remove = st.sidebar.selectbox(
        "Choose furniture to remove",
        st.session_state.active_furniture,
        key="furniture_to_remove"
    )

    if st.sidebar.button("Remove Furniture", key="remove_furniture"):
        st.session_state.active_furniture.remove(furniture_to_remove)
        st.rerun()

else:
    st.sidebar.caption("The room currently has no furniture.")


# Furniture status
st.sidebar.divider()
st.sidebar.subheader("Furniture Status")

for item in ALL_FURNITURE:
    if item in st.session_state.active_furniture:
        st.sidebar.success(f"{item} — In Room")
    else:
        st.sidebar.caption(f"{item} — Removed")



# --------------------------------------------------
# 5. Generate and place all furniture instances
# --------------------------------------------------

FURNITURE_GENERATORS = {
    "bed": create_bed,
    "table": create_table,
    "chair": create_chair,
    "sofa": create_sofa,
    "wardrobe": create_wardrobe,
    "cabinet": create_cabinet
}

# Generate and place every active instance.
all_furniture = {}

for instance in st.session_state.furniture_instances:

    if instance["name"] not in st.session_state.active_furniture:
        continue

    generator = FURNITURE_GENERATORS[instance["category"]]

    furniture_meshes = generator(
        width=instance["width"],
        depth=instance["depth"],
        height=instance["height"]
    )

    placed_meshes = place_furniture(
        furniture_meshes,
        x=instance["x"],
        y=instance["y"],
        rotation_deg=instance["rotation_deg"]
    )

    all_furniture[instance["id"]] = placed_meshes


# --------------------------------------------------
# 6. Prepare all furniture instances for validation
# --------------------------------------------------

furniture_data = []

for instance in st.session_state.furniture_instances:

    if instance["name"] not in st.session_state.active_furniture:
        continue

    furniture_data.append(
        FurnitureItem(
            category=instance["category"],
            width=instance["width"],
            depth=instance["depth"],
            height=instance["height"],
            x=instance["x"],
            y=instance["y"],
            rotation_deg=instance["rotation_deg"]
        )
    )

validation = validate_layout(room, furniture_data)
walkability = analyze_walkability(
    room,
    furniture_data,
    clearance=0.6
)

#analytics of the room 
analytics = calculate_room_analytics(
    room,
    furniture_data
)

# Layout Quality Scores

boundary_score = calculate_boundary_score(validation)

collision_score = calculate_collision_score(validation)

walkability_score = calculate_walkability_score(walkability)

utilization_score = calculate_utilization_score(analytics)

overall_score = calculate_layout_score(
    boundary_score,
    collision_score,
    walkability_score,
    utilization_score
)

layout_rating = get_layout_rating(overall_score)

# Room floor boundary
room_floor = box(
    -room.length / 2,
    -room.width / 2,
    room.length / 2,
    room.width / 2
)

# Clearance zones = room area minus walkable area
clearance_geometry = room_floor.difference(
    walkability["walkable_geometry"]
)

# --------------------------------------------------
# 7. Create 3D figure
# --------------------------------------------------

fig = go.Figure()

room_colors = {
    "floor": "#CDBB9A",
    "north_wall": "#EEEEEE",
    "south_wall": "#EEEEEE",
    "east_wall": "#EEEEEE",
    "west_wall": "#EEEEEE"
}

# Add room meshes
for name, mesh in room_meshes.items():

    # Hide north wall to expose the room interior
    if name == "north_wall":
        continue

    fig.add_trace(
        go.Mesh3d(
            x=mesh.vertices[:, 0],
            y=mesh.vertices[:, 1],
            z=mesh.vertices[:, 2],
            i=mesh.faces[:, 0],
            j=mesh.faces[:, 1],
            k=mesh.faces[:, 2],
            color=room_colors.get(name, "#EEEEEE"),
            name=name.replace("_", " ").title(),
            opacity=0.35 if "wall" in name else 1.0,
            flatshading=True
        )
    )

# Furniture colors
furniture_colors = {
    "bed_frame": "#795548",
    "mattress": "#F5F5F5",
    "headboard": "#5D4037",
    "pillow_1": "#B3E5FC",
    "pillow_2": "#B3E5FC",
    "tabletop": "#A67C52",
    "leg_1": "#795548",
    "leg_2": "#795548",
    "leg_3": "#795548",
    "leg_4": "#795548",
    "seat": "#C69C6D",
    "backrest": "#8D6E63",
    "wardrobe_body": "#8B5A2B",
"wardrobe_left_door": "#A06A3B",
"wardrobe_right_door": "#A06A3B",
"wardrobe_left_handle": "#D4AF37",
"wardrobe_right_handle": "#D4AF37",
"cabinet_body": "#795548",
"cabinet_left_door": "#A1887F",
"cabinet_right_door": "#A1887F",
"cabinet_left_handle": "#D4AF37",
"cabinet_right_handle": "#D4AF37",
}

# --------------------------------------------------
# Clearance and walkable area visualization
# --------------------------------------------------

walkable_trace = geometry_to_mesh_trace(
    walkability["walkable_geometry"],
    color="green",
    name="Walkable Space",
    z=0.025,
    opacity=0.45
)

clearance_trace = geometry_to_mesh_trace(
    clearance_geometry,
    color="orange",
    name="Clearance Zones",
    z=0.03,
    opacity=0.35
)

if walkable_trace is not None:
    fig.add_trace(walkable_trace)

if clearance_trace is not None:
    fig.add_trace(clearance_trace)

# Add furniture to scene
for furniture_name, components in all_furniture.items():

    for component_name, mesh in components.items():

        fig.add_trace(
            go.Mesh3d(
                x=mesh.vertices[:, 0],
                y=mesh.vertices[:, 1],
                z=mesh.vertices[:, 2],
                i=mesh.faces[:, 0],
                j=mesh.faces[:, 1],
                k=mesh.faces[:, 2],
                color=furniture_colors.get(
                    component_name, "#888888"
                ),
                name=f"{furniture_name} - {component_name}",
                flatshading=True
            )
        )

# --------------------------------------------------
# 8. Configure 3D scene
# --------------------------------------------------

fig.update_layout(
    height=800,
    margin=dict(l=0, r=0, t=30, b=0),
    scene=dict(
        xaxis=dict(title="X - Length (m)", range=[-2.8, 2.8]),
        yaxis=dict(title="Y - Width (m)", range=[-2.3, 2.3]),
        zaxis=dict(title="Z - Height (m)", range=[0, 3.2]),
        aspectmode="data",
        camera=dict(
            eye=dict(x=1.8, y=2.8, z=2.0)
        )
    ),
    legend=dict(
        title="Room Components",
        itemsizing="constant"
    )
)

# --------------------------------------------------
# 9. Layout validation
# --------------------------------------------------

st.divider()
st.subheader("Layout Validation")

if validation["valid"]:
    st.success(
        "Layout is valid — no collisions or boundary violations detected."
    )
else:
    st.warning("Layout contains spatial issues.")

if validation["collisions"]:
    st.write("### Furniture Collisions")

    for collision in validation["collisions"]:
        st.error(
            f"{collision['item_a']} overlaps {collision['item_b']} "
            f"(overlap area: {collision['overlap_area']:.4f} m²)"
        )

if validation["boundary_violations"]:
    st.write("### Boundary Violations")

    for violation in validation["boundary_violations"]:
        st.warning(
            f"{violation['item']} — {violation['message']}"
        )

# --------------------------------------------------
# 10. Layout Quality Score
# --------------------------------------------------

st.divider()
st.subheader("Layout Quality Assessment")

st.metric(
    label="Overall Layout Score",
    value=f"{overall_score}/100",
    delta=layout_rating
)

col1, col2, col3, col4 = st.columns(4)

col1.metric("Boundary Score", f"{boundary_score}/100")
col2.metric("Collision Score", f"{collision_score}/100")
col3.metric("Walkability Score", f"{walkability_score}/100")
col4.metric("Utilization Score", f"{utilization_score}/100")

# --------------------------------------------------
# 10. Display room
# --------------------------------------------------

st.plotly_chart(
    fig,
    use_container_width=True
)
# --------------------------------------------------
# 11. Room Space Analytics
# --------------------------------------------------

st.divider()
st.subheader("Room Space Analytics")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Floor Area",
    f"{walkability['total_area']:.2f} m²"
)

col2.metric(
    "Clearance Zone Area",
    f"{walkability['clearance_area']:.2f} m²"
)

col3.metric(
    "Walkable Area",
    f"{walkability['walkable_area']:.2f} m²"
)

col4.metric(
    "Walkability",
    f"{walkability['walkability_percentage']:.1f}%"
)


# --------------------------------------------------
# 12. Furniture Space Utilization
# --------------------------------------------------

st.subheader("Furniture Space Utilization")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Occupied Floor Area",
    f"{analytics['occupied_area']:.2f} m²"
)

col2.metric(
    "Free Floor Area",
    f"{analytics['free_area']:.2f} m²"
)

col3.metric(
    "Occupancy",
    f"{analytics['occupancy_percentage']:.1f}%"
)

# --------------------------------------------------
# 13. Floor Space Distribution Chart[Visual Chart Representation]
# --------------------------------------------------

st.subheader("Floor Space Distribution")

occupied_area = analytics["occupied_area"]

clearance_only_area = (
    walkability["clearance_area"] - occupied_area
)

walkable_area = walkability["walkable_area"]

fig_area = go.Figure(
    data=[
        go.Pie(
            labels=[
                "Occupied by Furniture",
                "Clearance Only",
                "Walkable Space"
            ],
            values=[
                occupied_area,
                clearance_only_area,
                walkable_area
            ],
            hole=0.55,
            textinfo="label+percent",
            marker=dict(
                colors=[
                    "#64748B",
                    "#E5A34B",
                    "#55A884"
                ]
            )
        )
    ]
)

fig_area.update_layout(
    height=450,
    title="Room Floor Area Distribution",
    legend=dict(
        orientation="h",
        y=-0.1
    ),
    margin=dict(
        l=20,
        r=20,
        t=60,
        b=60
    )
)

st.plotly_chart(
    fig_area,
    use_container_width=True
)
#Reusable function
category_areas = calculate_category_areas(room, furniture_data)
furniture_counts = calculate_furniture_counts(furniture_data)

# 14. Furniture Category Summary
st.subheader("Furniture Category Summary")

summary_data = []

for category, area in category_areas.items():
    summary_data.append({
        "Furniture Category": category.capitalize(),
        "Count": furniture_counts.get(category, 0),
        "Footprint Area (m²)": round(area, 2)
    })


if summary_data:
    st.table(summary_data)
else:
    st.info("No furniture available for analysis.")

# 15. Furniture Category Area Chart
st.subheader("Furniture Footprint by Category")

if category_areas:
    categories = list(category_areas.keys())
    areas = list(category_areas.values())

    fig_category = go.Figure(
        data=[
            go.Bar(
                x=categories,
                y=areas,
                text=[f"{area:.2f} m²" for area in areas],
                textposition="auto"
            )
        ]
    )

    fig_category.update_layout(
        title="Floor Area Occupied by Furniture Category",
        xaxis_title="Furniture Category",
        yaxis_title="Area (m²)",
        height=400,
        margin=dict(l=20, r=20, t=60, b=40)
    )

    st.plotly_chart(fig_category, use_container_width=True)

else:
    st.info("No furniture has been placed in the room.")