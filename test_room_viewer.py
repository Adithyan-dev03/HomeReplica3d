
import streamlit as st
import plotly.graph_objects as go

from modules.schema import RoomScene
from modules.geometry_engine import create_room_geometry


st.set_page_config(
    page_title="RoomReplica3D Viewer",
    layout="wide"
)

st.title("RoomReplica3D — Generated Room")

# 1. Define room data
room = RoomScene(
    room_name="Test Bedroom",
    length=5.0,
    width=4.0,
    height=3.0,
    wall_thickness=0.15,
    floor_color="#C9A66B",
wall_color="#E8E8E8"
)

# 2. Generate room meshes
meshes = create_room_geometry(room)

# 3. Assign colors
mesh_colors = {
    "floor": room.floor_color,
    "north_wall": room.wall_color,
    "south_wall": room.wall_color,
    "east_wall": room.wall_color,
    "west_wall": room.wall_color
}

# 4. Create Plotly figure
fig = go.Figure()

for name, mesh in meshes.items():

    # Temporarily hide the north wall to expose the room interior
    if name == "north_wall":
        continue

    vertices = mesh.vertices
    faces = mesh.faces

    fig.add_trace(
        go.Mesh3d(
            x=vertices[:, 0],
            y=vertices[:, 1],
            z=vertices[:, 2],

            i=faces[:, 0],
            j=faces[:, 1],
            k=faces[:, 2],

            color=mesh_colors[name],
            opacity=1.0,
            name=name.replace("_", " ").title(),

            flatshading=True,

            lighting=dict(
                ambient=0.5,
                diffuse=0.8,
                specular=0.2,
                roughness=0.8
            ),

            lightposition=dict(
                x=100,
                y=100,
                z=200
            )
        )
    )

# 5. Configure 3D scene
fig.update_layout(
    title=f"{room.room_name} — {room.length}m × {room.width}m × {room.height}m",

    scene=dict(
        xaxis_title="X — Length (m)",
        yaxis_title="Y — Width (m)",
        zaxis_title="Z — Height (m)",

        aspectmode="data",

       camera=dict(
    eye=dict(x=1.8, y=3.5, z=2.5)
)
    ),

    height=700,

    margin=dict(
        l=0,
        r=0,
        b=0,
    ),

    legend=dict(
        x=0.02,
        y=0.98
    )
)

# 6. Display room information
col1, col2, col3 = st.columns(3)

col1.metric("Length", f"{room.length} m")
col2.metric("Width", f"{room.width} m")
col3.metric("Height", f"{room.height} m")

# 7. Display interactive 3D model
st.plotly_chart(
    fig,
    use_container_width=True
)

st.success(f"Successfully generated {len(meshes)} room meshes.")
