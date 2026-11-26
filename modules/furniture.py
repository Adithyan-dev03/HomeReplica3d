
import trimesh


def create_bed(width=2.0, depth=1.8, height=0.5):
    """
    Generate a simple procedural bed.

    Local coordinate system:
        X = bed width
        Y = bed depth
        Z = vertical

    The bed is generated at the origin.
    """

    meshes = {}

    # Dimensions for individual components
    frame_height = height
    mattress_thickness = 0.20
    headboard_height = 0.65
    pillow_depth = 0.35

    # -------------------------
    # Bed frame
    # -------------------------
    frame = trimesh.creation.box(
        extents=[width, depth, frame_height]
    )

    frame.apply_translation(
        [0, 0, frame_height / 2]
    )

    meshes["bed_frame"] = frame

    # -------------------------
    # Mattress
    # -------------------------
    mattress = trimesh.creation.box(
        extents=[
            width * 0.96,
            depth * 0.94,
            mattress_thickness
        ]
    )

    mattress.apply_translation(
        [0, 0, frame_height + mattress_thickness / 2]
    )

    meshes["mattress"] = mattress

    # -------------------------
    # Headboard
    # -------------------------
    headboard = trimesh.creation.box(
        extents=[
            width,
            0.12,
            headboard_height
        ]
    )

    headboard.apply_translation(
        [
            0,
            -depth / 2 + 0.06,
            frame_height + headboard_height / 2
        ]
    )

    meshes["headboard"] = headboard

    # -------------------------
    # Pillows
    # -------------------------
    pillow_width = width * 0.38

    for index, x_position in enumerate(
        [-pillow_width / 2 - 0.05, pillow_width / 2 + 0.05]
    ):

        pillow = trimesh.creation.box(
            extents=[
                pillow_width,
                pillow_depth,
                0.12
            ]
        )

        pillow.apply_translation(
            [
                x_position,
                -depth / 2 + 0.35,
                frame_height + mattress_thickness + 0.06
            ]
        )

        meshes[f"pillow_{index + 1}"] = pillow

    return meshes


def create_table(width=1.2, depth=0.7, height=0.75):
    meshes = {}

    tabletop_thickness = 0.08
    leg_thickness = 0.07
    leg_height = height - tabletop_thickness

    # Tabletop
    tabletop = trimesh.creation.box(
        extents=[width, depth, tabletop_thickness]
    )

    tabletop.apply_translation(
        [0, 0, height - tabletop_thickness / 2]
    )

    meshes["tabletop"] = tabletop

    # Four legs
    leg_x = width / 2 - leg_thickness / 2
    leg_y = depth / 2 - leg_thickness / 2

    positions = [
        (-leg_x, -leg_y),
        (leg_x, -leg_y),
        (-leg_x, leg_y),
        (leg_x, leg_y),
    ]

    for index, (x, y) in enumerate(positions, start=1):
        leg = trimesh.creation.box(
            extents=[leg_thickness, leg_thickness, leg_height]
        )

        leg.apply_translation(
            [x, y, leg_height / 2]
        )

        meshes[f"leg_{index}"] = leg

    return meshes


def create_chair(width=0.45, depth=0.45, height=0.9):
    meshes = {}

    seat_height = 0.45
    seat_thickness = 0.08
    leg_thickness = 0.05
    backrest_thickness = 0.06
    backrest_height = height - seat_height

    # Seat
    seat = trimesh.creation.box(
        extents=[width, depth, seat_thickness]
    )

    seat.apply_translation(
        [0, 0, seat_height]
    )

    meshes["seat"] = seat

    # Four legs
    leg_height = seat_height - seat_thickness / 2
    leg_x = width / 2 - leg_thickness / 2
    leg_y = depth / 2 - leg_thickness / 2

    positions = [
        (-leg_x, -leg_y),
        (leg_x, -leg_y),
        (-leg_x, leg_y),
        (leg_x, leg_y),
    ]

    for index, (x, y) in enumerate(positions, start=1):
        leg = trimesh.creation.box(
            extents=[leg_thickness, leg_thickness, leg_height]
        )

        leg.apply_translation(
            [x, y, leg_height / 2]
        )

        meshes[f"leg_{index}"] = leg

    # Backrest (rear side = negative Y)
    backrest = trimesh.creation.box(
        extents=[width, backrest_thickness, backrest_height]
    )

    backrest.apply_translation(
        [0, -depth / 2 + backrest_thickness / 2,
         seat_height + backrest_height / 2]
    )

    meshes["backrest"] = backrest

    return meshes

import trimesh

def create_sofa(width=2.0, depth=0.9, height=0.85):
    sofa = {}

    def make_box(name, dimensions, position):
        mesh = trimesh.creation.box(extents=dimensions)
        mesh.apply_translation(position)
        sofa[name] = mesh

    # Base frame
    make_box(
        "sofa_base",
        [width, depth, 0.25],
        [0, 0, 0.125]
    )

    # Seat cushion
    make_box(
        "seat_cushion",
        [width * 0.78, depth * 0.65, 0.18],
        [0, -depth * 0.05, 0.34]
    )

    # Backrest
    make_box(
        "backrest",
        [width * 0.78, 0.18, height * 0.55],
        [0, depth * 0.35, height * 0.55]
    )

    # Left armrest
    make_box(
        "left_armrest",
        [width * 0.12, depth * 0.75, height * 0.65],
        [-width * 0.44, 0, height * 0.35]
    )

    # Right armrest
    make_box(
        "right_armrest",
        [width * 0.12, depth * 0.75, height * 0.65],
        [width * 0.44, 0, height * 0.35]
    )

    return sofa

def create_wardrobe(width=1.2, depth=0.6, height=2.0):
    wardrobe = {}

    def make_box(name, dimensions, position):
        mesh = trimesh.creation.box(extents=dimensions)
        mesh.apply_translation(position)
        wardrobe[name] = mesh

    # Main cabinet body
    make_box(
        "wardrobe_body",
        [width, depth, height],
        [0, 0, height / 2]
    )

    # Left door
    make_box(
        "wardrobe_left_door",
        [width * 0.48, 0.04, height * 0.92],
        [-width * 0.24, -depth / 2 - 0.02, height / 2]
    )

    # Right door
    make_box(
        "wardrobe_right_door",
        [width * 0.48, 0.04, height * 0.92],
        [width * 0.24, -depth / 2 - 0.02, height / 2]
    )

    # Left handle
    make_box(
        "wardrobe_left_handle",
        [0.025, 0.025, 0.18],
        [-width * 0.04, -depth / 2 - 0.05, height / 2]
    )

    # Right handle
    make_box(
        "wardrobe_right_handle",
        [0.025, 0.025, 0.18],
        [width * 0.04, -depth / 2 - 0.05, height / 2]
    )

    return wardrobe


def create_cabinet(width=1.0, depth=0.5, height=0.9):
    cabinet = {}

    def make_box(name, dimensions, position):
        mesh = trimesh.creation.box(extents=dimensions)
        mesh.apply_translation(position)
        cabinet[name] = mesh

    # Main cabinet body
    make_box(
        "cabinet_body",
        [width, depth, height],
        [0, 0, height / 2]
    )

    # Front doors
    make_box(
        "cabinet_left_door",
        [width * 0.48, 0.04, height * 0.9],
        [-width * 0.24, -depth / 2 - 0.02, height / 2]
    )

    make_box(
        "cabinet_right_door",
        [width * 0.48, 0.04, height * 0.9],
        [width * 0.24, -depth / 2 - 0.02, height / 2]
    )

    # Door handles
    make_box(
        "cabinet_left_handle",
        [0.025, 0.025, 0.12],
        [-width * 0.04, -depth / 2 - 0.05, height / 2]
    )

    make_box(
        "cabinet_right_handle",
        [0.025, 0.025, 0.12],
        [width * 0.04, -depth / 2 - 0.05, height / 2]
    )

    return cabinet
