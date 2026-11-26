
import streamlit as st
import plotly.graph_objects as go

st.set_page_config(layout="wide")

st.title("RoomReplica3D - 3D Visualization Test")

# Define cube vertices
x = [0, 1, 1, 0, 0, 1, 1, 0]
y = [0, 0, 1, 1, 0, 0, 1, 1]
z = [0, 0, 0, 0, 1, 1, 1, 1]

# Define triangular faces
i = [0, 0, 0, 1, 1, 2, 4, 4, 4, 5, 5, 6]
j = [1, 2, 3, 2, 5, 3, 5, 6, 7, 6, 2, 7]
k = [2, 3, 1, 5, 6, 7, 6, 7, 5, 2, 3, 3]

fig = go.Figure(
    data=[
        go.Mesh3d(
            x=x,
            y=y,
            z=z,
            i=i,
            j=j,
            k=k,
            color="skyblue",
            opacity=0.8,
            flatshading=True
        )
    ]
)

fig.update_layout(
    title="Interactive 3D Cube",
    scene=dict(
        xaxis_title="X",
        yaxis_title="Y",
        zaxis_title="Z",
        aspectmode="data"
    ),
    height=600
)

st.plotly_chart(fig, use_container_width=True)
