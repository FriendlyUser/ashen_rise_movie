"""S05. Mara's sled, borrowed at speed: down the terraced slope to the bridge foot."""
import math

import numpy as np

from kit import acting, fx
from kit.panda import mf

from .. import moves, props
from ..sets import slope as slopemod

FRAMES = 240
SET = "slope"
CUES = {"launch": 1.0, "carve_one": 3.0, "rock_near_miss": 6.0, "brake": 8.5}
STILLS = (0.5, 1.5, 3.5, 6.2, 9.0)

ACTION = [
    (0, 23, "Crest stance: Skip underfoot, tiller in paw, Tuk tucked in the tube with his head out. Deep crouch, ready. Unlit lantern posts line the slope (S13 plants its lights here)."),
    (24, 71, "Launch (f24/1.00): sled and Pao slide the slope line together, ash spray roosting behind, scarf streaming."),
    (72, 143, "Carve S (carve_one f72/3.00): two heading swings, weight-shift twist and rock, lantern posts whipping past. Side tracking camera with a touch of shake."),
    (144, 203, "Rock near-miss (rock_near_miss f144/6.00): deep crouch and twist, sled tips onto its edge, both paws windmill one beat, recovery."),
    (204, 239, "Brake (f204/8.50): feet drag, spray fan, full stop at the bridge foot. He stands, shakes ash from his ears, faces the bridge."),
]

# Terrace tops the sled rides (sets/slope.py): each (edge y, next top) drops the line
# smoothly 1.4 m before the edge, so the sled planes over the risers instead of clipping.
_DROPS = ((-8.75, 7.7), (-3.45, 6.4), (1.85, 5.1), (7.15, 3.8), (12.45, 2.5), (17.75, 1.2), (23.05, 0.7))


def _ground(y):
    z = 9.0
    for edge, top in _DROPS:
        z = z + (top - z) * fx.smooth(y, edge - 1.4, 1.4)
    return z


def _sled_pos(t):
    """Deck middle at t: smoothstep run down the terraces, carving in x, ending at the
    bridge foot (west bank, x -7.9). Pure function of t."""
    u = min(1.0, max(0.0, (t - 1.0) / 7.6))
    e = u * u * (3.0 - 2.0 * u)
    y = -12.0 + 35.2 * e
    x = 0.55 * math.sin(2 * math.pi * 2.2 * e) * (1.0 - 0.6 * e) - 7.9 * fx.smooth(e, 0.80, 0.20)
    return (x, y, _ground(y) + 0.05)


def _sled_at(t):
    """(at, heading) of the sled's deck middle at t: smoothstep run from launch to brake."""
    here = _sled_pos(t)
    nxt = _sled_pos(min(10.0, t + 0.06))
    return here, acting.heading_to(here, nxt)


def _slope_pitch(t):
    a, _ = _sled_at(max(0.0, t - 0.08))
    b, _ = _sled_at(t + 0.08)
    dz = b[2] - a[2]; dy = math.hypot(b[0] - a[0], b[1] - a[1])
    return math.degrees(math.atan2(-dz, max(0.2, dy)))


def act(t):
    f = t * 24.0
    at, heading = _sled_at(t)
    pose = moves.alive(t, seed=8, calm=0.5)
    pose.update(at=(at[0], at[1], at[2] + 0.06), heading=heading)
    # crouch ready, deeper at launch; carve weight shifts; near-miss at f144
    crouch = 14.0 + 10.0 * mf.bump(f, 16, 14) + 9.0 * fx.smooth(f, 24, 20)
    carve = math.sin(2 * math.pi * max(0.0, t - 1.0) / 3.8) * (1.0 - fx.smooth(f, 196, 20))
    pose["crouch"] = crouch + 16.0 * mf.bump(f, 140, 26)
    pose["twist"] = 16.0 * carve - 20.0 * mf.bump(f, 142, 22)
    pose["rock"] = 3.0 * carve
    pose["arm_l"] = mf.arm(58 + 14 * carve, -12, 0, 14)
    pose["arm_r"] = mf.arm(58 - 14 * carve, -12, 0, 14)
    wind = mf.bump(f, 144, 18)
    if wind > 0.01:
        pose["arm_l"] = mf.arm(90 + 25 * math.sin(2 * math.pi * (t - 6.0) * 2.0), -6, 0, 16)
        pose["arm_r"] = mf.arm(90 - 25 * math.sin(2 * math.pi * (t - 6.0) * 2.0), -6, 0, 16)
    pose = moves.face(pose, "happy", 0.45 * fx.smooth(f, 30, 30) * (1.0 - fx.smooth(f, 138, 14)))
    pose = moves.face(pose, "scared", mf.bump(f, 144, 20) * 0.8)
    # brake and stand: tiller grip to the end, then ears shake
    if f > 200:
        k = fx.smooth(f, 200, 20)
        pose["crouch"] *= (1.0 - k)
        shake = mf.bump(f, 216, 18)
        pose["head_tilt"] = pose.get("head_tilt", 0.0) + 10.0 * shake * math.sin(2 * math.pi * (t - 9.0) * 3.0)
        pose["heading"] = moves.turned(pose["heading"], 115.0, fx.smooth(f, 218, 16))
        pose = moves.face(pose, "resolve", fx.smooth(f, 222, 14) * 0.6)
    return pose


def camera(t):
    at, heading = _sled_at(t)
    c = np.array(at, float)
    speed = 1.0 - fx.smooth(t * 24.0, 200, 24)
    shake = fx.shake(t, 0.035 * speed, 8.0, seed=9)
    cam_at = c + np.array([-6.4 + shake[0], -0.5 + shake[1], 2.3 + shake[2]])
    return dict(at=tuple(cam_at), look=tuple(c + np.array([0.9, 0.5, 0.5])), lens=38)


def dress(stage):
    kept = stage.kept
    kept["sled"] = props.make_sled(stage, "s05sled")
    kept["tube"] = props.make_tube(stage, "s05tube")
    kept["crow"] = props.make_crow(stage, "s05crow")
    kept["scarf"] = props.make_scarf(stage, "s05scarf")
    kept["spray_mat"] = stage.paint("s05_spray", "#a79d8b", rough=1.0)
    # unlit lantern glass in the posts (S13 will light its own copies in this set)
    for i, (y, z) in enumerate(slopemod.LAMP_HEADS):
        mat = stage.paint("s05_lantern%d" % i, "#8a7a5c", rough=0.6)
        glass = stage.shape("s05_lampglass%d" % i, *props.ball_mesh(0.13), material=mat)
        stage.place(glass, at=(4.6, y, z))


def tick(stage, t):
    kept = stage.kept
    f = t * 24.0
    at, heading = _sled_at(t)
    carve = math.sin(2 * math.pi * max(0.0, t - 1.0) / 3.8) * (1.0 - fx.smooth(f, 196, 20))
    tip = mf.bump(f, 142, 24)
    props.place_group(kept["sled"], at=(at[0], at[1], at[2] + 0.01), heading=heading,
                      pitch=_slope_pitch(t), roll=7.0 * carve + 16.0 * tip)
    # Tuk rides in the tube behind Pao, head up, wings paddling in the spray
    rad = math.radians(heading)
    fwd = np.array([math.sin(rad), -math.cos(rad), 0.0])
    crow_pos = np.array(at, float) - fwd * 0.62 + np.array([0.0, 0.0, 0.72 + 0.04 * math.sin(2 * math.pi * t * 2.0)])
    for obj, lat, lturn, size in kept["tube"]:
        stage.hold(obj, "body", at=(lat[0], lat[1] + 0.30, lat[2] + 0.15), turn=(18.0 + lturn[0], 0.0, 0.0), size=1.0)
    paddle = 16.0 * math.sin(2 * math.pi * t * 1.6) * (1.0 - fx.smooth(f, 200, 16))
    props.place_group(kept["crow"], at=tuple(crow_pos), heading=heading, pitch=6.0,
                      extra={kept["crow"][4][0].name: ((0, 0, 0), (0, paddle, 0)), kept["crow"][5][0].name: ((0, 0, 0), (0, -paddle, 0))})
    for obj, lat, lturn, size in kept["scarf"]:
        stream = fx.smooth(f, 24, 30) * (1.0 - fx.smooth(f, 205, 14))
        stage.hold(obj, "chest", at=(lat[0], lat[1] - 0.02 - 0.10 * stream, lat[2] + 0.16 + 0.10 * stream),
                   turn=(10.0 - 118.0 * stream + lturn[0], 0.0, lturn[2]), size=1.0)
    # ash spray rooster tail while moving
    if 1.0 < t < 8.9:
        throw = fx.burst(220, 31, (at[0] - fwd[0] * 0.9, at[1] - fwd[1] * 0.9, at[2] + 0.15),
                         speed=1.5, up=0.55, spread=0.16, size=(0.008, 0.03), life=(0.5, 1.1))
        places, there = fx.fly(throw, (t - 1.0) % 0.45, pull=3.2)
        if np.any(there):
            stage.motes("s05_spray", places[there], fx.fade(throw, (t - 1.0) % 0.45)[there], material=kept["spray_mat"])