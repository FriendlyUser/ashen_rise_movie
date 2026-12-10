"""S17. Title shot: open crown over the valley, sun high, the dotted path of lights below."""
import math

import numpy as np

from kit import acting, fx
from kit.panda import mf

from .. import moves, props
from ..sets import gate as gateset

FRAMES = 120
SET = "gate"
CUES = {"title_in": 1.0}
STILLS = (0.5, 2.5, 4.8)
CELL = 3.2

ACTION = [
    (0, 119, "Slow push wide: the open mirror crown over the valley, sun high and warm, Pao small at the crank looking up, convoy lantern dots still visible below. Title (title_in f24/1.00 s) fades in at frame-left sky and holds to the fade-out."),
]

STAND = (0.15, -0.5, 0.0)


def act(t):
    pose = moves.alive(t, seed=26, calm=0.5)
    pose.update(at=STAND, heading=176.0)
    pose = moves.look_at(pose, gateset.CROWN_AT, head=0.8)
    pose = moves.face(pose, "wonder", 0.7)
    return pose


def camera(t):
    k = fx.smooth(t, 0.0, 5.0)
    at = fx.mix((5.6, -12.0, 4.3), (4.6, -10.2, 4.1), k)
    return dict(at=at, look=(0.0, 2.6, 4.6), lens=32)


def dress(stage):
    kept = stage.kept
    kept["petals"] = [props.make_mirror_petal(stage, "s17petal%d" % i) for i in range(6)]
    kept["sun"] = [(o, a, tn, (11.0, 1.1, 11.0)) for (o, a, tn, s) in props.make_sun(stage, "s17sun")]
    kept["beam_spot"] = stage.spot(at=(0.0, 3.0, 8.6), look=(8.5, 16.0, -0.8), strength=2000.0, colour="#ffe9c0", cone=26.0, size=0.4, name="BeamSpot17")
    shaft = stage.shaft("s17beam", at=(0.0, 3.0, 8.6), look=(8.5, 16.0, -0.8), wide=2.4, hue="#fff3d6", strength=1.2)
    # convoy light dots far below (the path home, still lit)
    kept["dots"] = []
    for i in range(6):
        mat = stage.paint("s17_dot%d" % i, "#ffca7a", rough=0.6, glow="#ffb45e", glows=1.6)
        dot = stage.shape("s17_dot%d" % i, *props.ball_mesh(0.22), material=mat)
        stage.place(dot, at=(-6.0 + i * 1.8, 8.0 + i * 1.4, -1.2 + i * 0.35))
        kept["dots"].append(mat)


def tick(stage, t):
    kept = stage.kept
    # crown fully open, held: petals at their S14 end pose
    for i, petal in enumerate(kept["petals"]):
        ang = math.radians(i * 60.0 + 15.0)
        cx, cy, cz = gateset.CROWN_AT
        outward = np.array([math.sin(ang), math.cos(ang) * 0.35, 0.0])
        base = np.array([cx, cy, cz]) + outward * 1.6
        base[2] -= 0.15
        props.place_group(petal, at=tuple(base), heading=math.degrees(ang) + 180.0, pitch=-6.0)
    props.place_group(kept["sun"], at=(-10.0, 36.0, 13.0))
    stage.glows("s17sun_glow", strength=3.2)
    stage.glows("beacon", strength=2.2 * (0.75 + 0.25 * math.sin(2 * math.pi * t / 2.4)))