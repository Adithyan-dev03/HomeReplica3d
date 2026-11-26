
import streamlit as st
import plotly.graph_objects as go

from modules.furniture import create_bed

st.set_page_config(page_title="Bed 3D Viewer", layout="wide")

st.title("🛏️ Procedural Bed Viewer")
st.caption("Interactive 3D furniture visualization")

bed_meshes = create_bed(width=2.0, depth=1.8, height=0.5)

colors = {
    "bed_frame": "#795548",
    "mattress": "#F5F5F5",
    "headboard": "#5D4037",
    "pillow_1": "#B3E5FC",
    "pillow_2": "#B3E5FC",
}

fig = go.Figure()

for name, mesh in bed_meshes.items():
    fig.add_trace(
        go.Mesh3d(
            x=mesh.vertices[:, 0],
            y=mesh.vertices[:, 1],
            z=mesh.vertices[:, 2],
            i=mesh.faces[:, 0],
            j=mesh.faces[:, 1],
            k=mesh.faces[:, 2],
            color=colors[name],
            name=name.replace("_", " ").title(),
            opacity=1.0,
            flatshading=True,
        )
    )

fig.update_layout(
    height=700,
    scene=dict(
        xaxis_title="Width (m)",
        yaxis_title="Depth (m)",
        zaxis_title="Height (m)",
        aspectmode="data",
        camera=dict(
            eye=dict(x=2.0, y=2.0, z=1.5)
        ),
    ),
    margin=dict(l=0, r=0, t=30, b=0),
    legend=dict(
        title="Bed Components"
    ),
)

st.plotly_chart(fig, use_container_width=True)
