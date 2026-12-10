"""Animated props for ASHEN RISE, built as shapes on the stage (origin at their middles).

Static scenery is Sculta (sets/*.sculta). Everything a shot moves in tick is made here
instead, for one reason: a shape made with stage.shape has its origin at its own middle,
so place()/rotation turn it about itself, predictably, in every frame. A prop is a list of
parts, each (object, local_at, local_turn_degrees, local_size): place_group() puts the
whole prop at a place and heading, exactly as a function of t.

    parts = props.make_crow(stage, "tuk")
    props.place_group(parts, at=(1, 2, 1.2), heading=40, pitch=8, wing=35*flap)
"""
import math

import numpy as np

# mathutils (Blender) is imported inside the functions that need it, so the kit's
# no-Blender checks (list/check/validate, Python 3.12) can import this module.


# ---------------------------------------------------------------- meshes (centred)

def box_mesh(sx, sy, sz):
    x, y, z = sx / 2, sy / 2, sz / 2
    corners = np.array([[-x, -y, -z], [x, -y, -z], [x, y, -z], [-x, y, -z],
                        [-x, -y, z], [x, -y, z], [x, y, z], [-x, y, z]], float)
    tris = np.array([[0, 1, 2], [0, 2, 3], [4, 6, 5], [4, 7, 6], [0, 4, 5], [0, 5, 1],
                     [1, 5, 6], [1, 6, 2], [2, 6, 7], [2, 7, 3], [3, 7, 4], [3, 4, 0]])
    return corners, tris


def cyl_mesh(r, h, segs=14, taper=1.0):
    a = np.linspace(0, 2 * math.pi, segs, endpoint=False)
    ring = np.stack([np.cos(a), np.sin(a)], axis=1)
    corners, tris = [], []
    for z, rr in ((-h / 2, r), (h / 2, r * taper)):
        corners.extend([[rr * c[0], rr * c[1], z] for c in ring])
    corners.append([0, 0, -h / 2]); corners.append([0, 0, h / 2])
    cb, ct = 2 * segs, 2 * segs + 1
    for i in range(segs):
        j = (i + 1) % segs
        tris.append([i, j, segs + j]); tris.append([i, segs + j, segs + i])
        tris.append([cb, j, i]); tris.append([ct, segs + i, segs + j])
    return np.array(corners, float), np.array(tris)


def ball_mesh(r=1.0, rings=8, segs=12):
    verts = []
    for j in range(rings + 1):
        phi = math.pi * j / rings
        for i in range(segs):
            th = 2 * math.pi * i / segs
            verts.append((r * math.sin(phi) * math.cos(th), r * math.sin(phi) * math.sin(th), r * math.cos(phi)))
    tris = []
    for j in range(rings):
        for i in range(segs):
            a = j * segs + i; b = j * segs + (i + 1) % segs
            tris.append([a, b, b + segs]); tris.append([a, b + segs, a + segs])
    return np.array(verts, float), np.array(tris)


def torus_mesh(R=0.3, r=0.05, rings=20, segs=10):
    verts, tris = [], []
    for i in range(rings):
        a = 2 * math.pi * i / rings
        for j in range(segs):
            b = 2 * math.pi * j / segs
            verts.append(((R + r * math.cos(b)) * math.cos(a), (R + r * math.cos(b)) * math.sin(a), r * math.sin(b)))
    for i in range(rings):
        for j in range(segs):
            a = i * segs + j; b = ((i + 1) % rings) * segs + j
            c = ((i + 1) % rings) * segs + (j + 1) % segs; d = i * segs + (j + 1) % segs
            tris.append([a, b, c]); tris.append([a, c, d])
    return np.array(verts, float), np.array(tris)


def _part(stage, name, mesh, material, at=(0.0, 0.0, 0.0), turn=(0.0, 0.0, 0.0), size=(1.0, 1.0, 1.0)):
    corners, tris = mesh
    obj = stage.shape(name, corners, tris, material=material)
    return (obj, tuple(at), tuple(turn), tuple(size))


def _rot(heading=0.0, pitch=0.0, roll=0.0):
    """Matrix for a prop: yaw (heading, 0 faces -y), then pitch about its right, then roll."""
    from mathutils import Matrix
    yaw = Matrix.Rotation(math.radians(heading), 4, 'Z')
    pit = Matrix.Rotation(math.radians(pitch), 4, 'X')
    rol = Matrix.Rotation(math.radians(roll), 4, 'Y')
    return yaw @ pit @ rol


def place_group(parts, at=(0.0, 0.0, 0.0), heading=0.0, pitch=0.0, roll=0.0, extra=None):
    """Put a prop (from a make_* here) at a place and heading. `extra` maps a part's object
    name to (extra_at, extra_turn) in the prop's own frame: wings flap, keys spin."""
    from mathutils import Euler, Vector
    rot = _rot(heading, pitch, roll)
    base = Vector(at)
    for obj, local_at, local_turn, size in parts:
        lat = Vector(local_at)
        eat, eturn = (extra or {}).get(obj.name, ((0.0, 0.0, 0.0), (0.0, 0.0, 0.0)))
        world_local = rot @ (lat + Vector(eat))
        obj.location = base + world_local
        m = rot @ Euler(tuple(math.radians(a) for a in local_turn), 'XYZ').to_matrix().to_4x4()
        if eturn != (0.0, 0.0, 0.0):
            m = m @ Euler(tuple(math.radians(a) for a in eturn), 'XYZ').to_matrix().to_4x4()
        obj.rotation_euler = m.to_euler()
        obj.scale = size
    return parts


def spin_wheel(obj, angle_deg, facing="y"):
    """Spin a wheel built facing +z (torus in its XY plane) about its own axle, turned to
    face -y (the camera side of a door/deck, the kit's front). Angle is a function of t."""
    from mathutils import Quaternion
    # Native ring in XY (axle Z): spin about Z in its own plane, then face -y by Rx90.
    # Needs rotation_mode XYZ (the set builds set it on every brought part).
    q_face = Quaternion((1.0, 0.0, 0.0), math.radians(90.0)) if facing == "y" else Quaternion()
    q_spin = Quaternion((0.0, 0.0, 1.0), math.radians(angle_deg))
    obj.rotation_euler = (q_face @ q_spin).to_euler()


# ---------------------------------------------------------------- the cast of objects

def make_crow(stage, prefix="crow"):
    """Tuk, the clockwork crow: tin body, head, beak, tail, two wing plates, wind-up key.
    Forward is -y in its own frame, as Panda faces. Wing parts are named prefix_wing_l/r
    (flap via place_group extra), the key prefix_key (spin via extra turn)."""
    tin = stage.paint(prefix + "_tin", "#2c2e33", rough=0.45, metal=0.8)
    brass = stage.paint(prefix + "_brass", "#b08a3e", rough=0.4, metal=0.85)
    parts = [
        _part(stage, prefix + "_body", ball_mesh(0.16), tin, at=(0, 0, 0), size=(0.85, 1.5, 0.9)),
        _part(stage, prefix + "_head", ball_mesh(0.105), tin, at=(0, -0.20, 0.10)),
        _part(stage, prefix + "_beak", cyl_mesh(0.045, 0.16, 10, taper=0.15), brass, at=(0, -0.31, 0.09), turn=(-90.0, 0.0, 0.0)),
        _part(stage, prefix + "_tail", box_mesh(0.20, 0.24, 0.035), tin, at=(0, 0.26, 0.05), turn=(18.0, 0.0, 0.0)),
        _part(stage, prefix + "_wing_l", box_mesh(0.34, 0.26, 0.022), tin, at=(-0.21, 0.02, 0.07)),
        _part(stage, prefix + "_wing_r", box_mesh(0.34, 0.26, 0.022), tin, at=(0.21, 0.02, 0.07)),
        _part(stage, prefix + "_key", cyl_mesh(0.028, 0.12, 10), brass, at=(0, 0.10, 0.20), turn=(90.0, 0.0, 0.0)),
        _part(stage, prefix + "_keybow", torus_mesh(0.055, 0.016, 14, 8), brass, at=(0, 0.10, 0.27), turn=(90.0, 0.0, 0.0)),
        _part(stage, prefix + "_eye_l", ball_mesh(0.022), brass, at=(-0.065, -0.27, 0.13)),
        _part(stage, prefix + "_eye_r", ball_mesh(0.022), brass, at=(0.065, -0.27, 0.13)),
    ]
    return parts


def make_sled(stage, prefix="sled"):
    """Skip, Mara's ash sled: two runners, slatted deck, tiller with her blue-grey scarf.
    Forward -y, origin on the deck's underside middle."""
    wood = stage.paint(prefix + "_wood", "#7a5a3c", rough=0.85)
    dark = stage.paint(prefix + "_dark", "#4c3a26", rough=0.9)
    scarf = stage.paint(prefix + "_scarf", "#5a6a7a", rough=1.0)
    parts = [
        _part(stage, prefix + "_run_l", box_mesh(0.07, 1.9, 0.10), dark, at=(-0.34, 0, -0.10)),
        _part(stage, prefix + "_run_r", box_mesh(0.07, 1.9, 0.10), dark, at=(0.34, 0, -0.10)),
        _part(stage, prefix + "_nose", box_mesh(0.75, 0.30, 0.07), dark, at=(0, -1.0, 0.02), turn=(-24.0, 0.0, 0.0)),
    ]
    for i, y in enumerate((-0.75, -0.38, 0.0, 0.38, 0.75)):
        parts.append(_part(stage, "%s_slat%d" % (prefix, i), box_mesh(0.82, 0.26, 0.05), wood, at=(0, y, 0.02)))
    parts.append(_part(stage, prefix + "_tiller", cyl_mesh(0.035, 0.85, 10), wood, at=(0.30, 0.72, 0.30), turn=(52.0, 0.0, 0.0)))
    parts.append(_part(stage, prefix + "_tillerscarf", torus_mesh(0.09, 0.032, 12, 8), scarf, at=(0.30, 0.62, 0.52), turn=(70.0, 0.0, 0.0)))
    parts.append(_part(stage, prefix + "_back", box_mesh(0.78, 0.06, 0.34), wood, at=(0, 0.92, 0.22)))
    return parts


def make_handbell(stage, prefix="handbell"):
    """The handbell of S16: bell body (tapered cylinder, open end down -z), handle, clapper."""
    brass = stage.paint(prefix + "_brass", "#c99a40", rough=0.35, metal=0.85)
    wood = stage.paint(prefix + "_wood", "#5a3d24", rough=0.8)
    return [
        _part(stage, prefix + "_body", cyl_mesh(0.115, 0.20, 20, taper=0.55), brass, at=(0, 0, -0.10)),
        _part(stage, prefix + "_lip", torus_mesh(0.115, 0.02, 20, 8), brass, at=(0, 0, -0.20), turn=(0.0, 0.0, 0.0)),
        _part(stage, prefix + "_handle", cyl_mesh(0.028, 0.20, 10), wood, at=(0, 0, 0.10)),
        _part(stage, prefix + "_top", ball_mesh(0.045), brass, at=(0, 0, 0.21)),
    ]


def make_key(stage, prefix="key"):
    """The gate key (Tuk's, from S10): shaft, bow ring, one tooth. Forward along +z shaft."""
    brass = stage.paint(prefix + "_brass", "#b08a3e", rough=0.4, metal=0.85)
    return [
        _part(stage, prefix + "_shaft", cyl_mesh(0.030, 0.30, 10), brass, at=(0, 0, 0)),
        _part(stage, prefix + "_bow", torus_mesh(0.075, 0.020, 16, 8), brass, at=(0, 0, 0.20)),
        _part(stage, prefix + "_tooth", box_mesh(0.05, 0.05, 0.11), brass, at=(0, 0.055, -0.10)),
    ]


def make_scarf(stage, prefix="scarf", hue="#c93a2e"):
    """Grandma Wren's red scarf as a soft ring (worn flat) -- shots place it worn, held out
    (S15), or knotted. One part, origin at its middle, ring in the XY plane."""
    cloth = stage.paint(prefix + "_cloth", hue, rough=1.0, sheen=0.4)
    return [_part(stage, prefix + "_ring", torus_mesh(0.17, 0.055, 22, 10), cloth, size=(0.92, 1.0, 0.62)),
            _part(stage, prefix + "_tail", box_mesh(0.13, 0.30, 0.045), cloth, at=(0.14, -0.20, -0.03), turn=(10.0, 0.0, 12.0))]


def make_tube(stage, prefix="tube"):
    """The letter tube Pao carries on his back (Act I): cylinder, cap, strap."""
    tin = stage.paint(prefix + "_tin", "#6a6e72", rough=0.5, metal=0.7)
    leather = stage.paint(prefix + "_leather", "#5a4030", rough=0.9)
    return [
        _part(stage, prefix + "_body", cyl_mesh(0.075, 0.52, 14), tin),
        _part(stage, prefix + "_cap", cyl_mesh(0.085, 0.09, 14), leather, at=(0, 0, 0.30)),
        _part(stage, prefix + "_strap", torus_mesh(0.10, 0.022, 16, 8), leather, at=(0, 0, 0.10)),
    ]


def make_letter(stage, prefix="letter", hue="#e8ddc4"):
    """A paper letter: thin box with a folded flap (two parts)."""
    paper = stage.paint(prefix + "_paper", hue, rough=0.95)
    return [
        _part(stage, prefix + "_sheet", box_mesh(0.30, 0.02, 0.20), paper),
        _part(stage, prefix + "_flap", box_mesh(0.30, 0.02, 0.09), paper, at=(0, 0.012, 0.055), turn=(0.0, 0.0, 0.0)),
    ]


def make_tide_bank(stage, prefix="tide", width=30.0):
    """The Ash Tide's front: a long rolling bank (main mass + crest balls), origin at its
    foot middle, front face towards -y. Shots translate it (S03, S12) and dress curtains."""
    ash = stage.paint(prefix + "_ash", "#8d8578", rough=1.0)
    ash2 = stage.paint(prefix + "_ash2", "#7d7668", rough=1.0)
    parts = [_part(stage, prefix + "_mass", box_mesh(width, 3.2, 6.5), ash, at=(0, 1.6, 3.25))]
    n = int(width // 1.9) + 1
    for i in range(n):
        x = -width / 2 + (i + 0.5) * width / n
        parts.append(_part(stage, "%s_crest%d" % (prefix, i), ball_mesh(1.0), ash2, at=(x, 0.7, 5.95), size=(2.3, 1.6, 1.0)))
    return parts


def make_mirror_petal(stage, prefix):
    """One Sky Gate mirror panel: a flattened, slightly dished panel (S14), origin middle."""
    mirror = stage.paint(prefix + "_mirror", "#cfd8de", rough=0.12, metal=0.9, sheen=0.2)
    back = stage.paint(prefix + "_back", "#7a6a55", rough=0.7, metal=0.4)
    return [
        _part(stage, prefix + "_face", box_mesh(1.5, 0.06, 2.0), mirror),
        _part(stage, prefix + "_rib", box_mesh(0.10, 0.10, 1.9), back, at=(0, 0.06, 0)),
    ]


def make_sun(stage, prefix="sun"):
    """The real sun disc (S15-S17): a big flattened emissive ball. Shots place and raise it."""
    glow = stage.glow(prefix + "_glow", "#ffe9b8", glows=6.0, lights=False)
    return [_part(stage, prefix + "_disc", ball_mesh(1.0, 16, 28), glow, size=(5.5, 0.7, 5.5))]


def make_paper_figure(stage, prefix, hue="#4a443c", head="#6a6055"):
    """A town silhouette for S13/S16: a soft body capsule and head, flat-ish, origin at feet."""
    body_m = stage.paint(prefix + "_body", hue, rough=1.0)
    head_m = stage.paint(prefix + "_head", head, rough=1.0)
    return [
        _part(stage, prefix + "_body", ball_mesh(0.30), body_m, at=(0, 0, 0.55), size=(0.62, 0.42, 1.85)),
        _part(stage, prefix + "_head", ball_mesh(0.13), head_m, at=(0, 0, 1.22)),
    ]


def make_broom(stage, prefix="broom"):
    """The broom standard of S13: stick + head, origin at stick foot."""
    wood = stage.paint(prefix + "_wood", "#7a5a3c", rough=0.9)
    straw = stage.paint(prefix + "_straw", "#a68f66", rough=1.0)
    return [
        _part(stage, prefix + "_stick", cyl_mesh(0.025, 1.35, 8), wood, at=(0, 0, 0.68)),
        _part(stage, prefix + "_head", cyl_mesh(0.11, 0.30, 10, taper=0.6), straw, at=(0, 0, 1.45)),
    ]