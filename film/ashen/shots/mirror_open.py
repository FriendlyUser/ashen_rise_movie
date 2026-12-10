"""S14. The crown opens like a flower that waited twelve years to be asked properly."""
import math

import numpy as np

from kit import acting, fx
from kit.panda import mf

from .. import moves, props
from ..sets import gate as gateset
from .. import world

FRAMES = 240
SET = "gate"
CUES = {"petal_one": 2.0, "beam_strike": 5.0, "green_catch": 7.0, "crown_open": 8.5}
STILLS = (0.8, 3.0, 5.5, 8.0, 9.6)
CELL = 3.2

ACTION = [
    (0, 47, "Closed bud silhouette against the ash sky, beacon pulsing once; Pao small at the crank below, Tuk a shoulder knob. Wide and still."),
    (48, 119, "Petals unfold (petal_one f48/2.00 s): mirror panels rotate open in tick sequence, one beat apart, motes brightening in the opening wedge."),
    (120, 167, "Beam strike (beam_strike f120/5.00 s): the shaft light intensifies, the sun's edge appears behind the crown; Pao shields his eyes, then lowers the paw slowly (awe)."),
    (168, 239, "Green catch (green_catch f168/7.00 s): the far-ridge grass patch swaps grey to green in the beam -- the only green in the film. Crown fully flowered (crown_open f204/8.50 s); wide hold as white-gold wins the frame."),
]

STAND = (0.15, -0.5, 0.0)


def act(t):
    f = t * 24.0
    pose = moves.alive(t, seed=23, calm=0.5)
    pose.update(at=STAND, heading=176.0)
    pose = moves.look_at(pose, gateset.CROWN_AT, head=0.8)
    # shield eyes at the strike, lower slowly into awe
    shield = mf.bump(f, 114, 30)
    if shield > 0.01:
        pose["arm_r"] = mf.arm(70 + 60 * shield, 24, 0, 18)
    pose = moves.face(pose, "awe", fx.smooth(f, 128, 26) * 0.85)
    pose["head_nod"] = pose.get("head_nod", 0.0) - 10.0 * fx.smooth(f, 120, 30)
    return pose


def camera(t):
    k = fx.smooth(t, 0.0, 10.0)
    at = fx.mix((5.9, -12.5, 3.5), (5.2, -11.0, 3.8), k)
    return dict(at=at, look=(0.0, 2.0, 4.3), lens=28)


def dress(stage):
    kept = stage.kept
    made = kept["gate"]
    kept["petals"] = []
    for i in range(6):
        kept["petals"].append(props.make_mirror_petal(stage, "s14petal%d" % i))
    kept["beam"] = stage.shaft("s14beam", at=(0.0, 3.0, 8.6), look=(8.5, 16.0, -0.8), wide=2.4, hue="#fff3d6", strength=0.0)
    kept["beam_spot"] = stage.spot(at=(0.0, 3.0, 8.6), look=(8.5, 16.0, -0.8), strength=0.0, colour="#ffe9c0", cone=26.0, size=0.4, name="BeamSpot")
    kept["sun"] = props.make_sun(stage, "s14sun")
    kept["sun"] = [(o, a, tn, (9.0, 1.0, 9.0)) for (o, a, tn, s) in kept["sun"]]
    kept["grass"] = made["grass_patch2"]
    kept["grass_grey"] = made["grass_patch2"].data.materials[0]
    kept["grass_green"] = stage.paint("s14_grass_green", "#3fae4a", rough=1.0)
    kept["crow"] = props.make_crow(stage, "s14crow")
    kept["scarf"] = props.make_scarf(stage, "s14scarf")


def _petal_pose(i, t):
    """Petal i's (at, heading, pitch): radial around the crown, tilting open in sequence."""
    f = t * 24.0
    open_u = fx.smooth(f, 48 + i * 13, 44)
    ang = math.radians(i * 60.0 + 15.0)
    cx, cy, cz = gateset.CROWN_AT
    outward = np.array([math.sin(ang), math.cos(ang) * 0.35, 0.0])
    base = np.array([cx, cy, cz]) + outward * (0.55 + 1.05 * open_u)
    base[2] += 1.05 * (1.0 - open_u) - 0.15 * open_u
    heading = math.degrees(ang) + 180.0
    pitch = 68.0 * (1.0 - open_u) - 6.0
    return tuple(base), heading, pitch


def tick(stage, t):
    kept = stage.kept
    f = t * 24.0
    for i, petal in enumerate(kept["petals"]):
        at, heading, pitch = _petal_pose(i, t)
        props.place_group(petal, at=at, heading=heading, pitch=pitch)
    # beam: off until the strike, then white-gold wins
    beam = fx.smooth(f, 120, 26)
    try:
        stage.glows("s14beam", strength=3.0 * beam)
    except Exception:
        pass
    try:
        kept["beam_spot"].data.energy = 2600.0 * beam
    except Exception:
        pass
    # sun edge behind the crown, rising through the strike
    sun_u = fx.smooth(f, 112, 70)
    props.place_group(kept["sun"], at=(-9.0, 34.0, 7.0 + 5.5 * sun_u))
    stage.glows("s14sun_glow", strength=0.8 + 2.6 * sun_u)
    # the one green beat
    if f >= 168:
        kept["grass"].data.materials[0] = kept["grass_green"]
    # beacon breathing once open
    stage.glows("beacon", strength=0.35 + 2.4 * fx.smooth(f, 204, 24) * (0.7 + 0.3 * math.sin(2 * math.pi * t / 2.4)))
    # Pao's awe details: scarf flat in the new light, Tuk shading with a wing plate
    for obj, lat, lturn, size in kept["scarf"]:
        stage.hold(obj, "chest", at=(lat[0], lat[1] - 0.02, lat[2] + 0.16), turn=(8.0 + lturn[0], 0.0, lturn[2]), size=1.0)
    shade = mf.bump(f, 118, 34)
    props.place_group(kept["crow"], at=(0.42, -0.55, 1.12), heading=355.0, pitch=2.0,
                      extra={kept["crow"][4][0].name: ((0, 0, 0), (0, -14.0 - 30.0 * shade, 0)),
                             kept["crow"][5][0].name: ((0, 0, 0), (0, 14.0 + 30.0 * shade, 0))})