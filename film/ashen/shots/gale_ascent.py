"""S09. The outside ladder at the tower rim, in the Tide's breath: lean, grip, ignore."""
import math

import numpy as np

from kit import acting, fx
from kit.panda import mf

from .. import moves, props

FRAMES = 240
SET = "gate"
CUES = {"ladder_grab": 1.0, "gale_peak": 4.0, "crow_blown": 5.5, "deck_reach": 8.0}
STILLS = (1.2, 3.0, 4.5, 6.0, 8.5)

ACTION = [
    (0, 23, "At the tower rim ladder below the deck, wind rising: he grabs the rungs with both paws (ladder_grab f24); the scarf snaps horizontal for the first time."),
    (24, 95, "Ladder climb in the gale: lean-in pose, slow alternating reaches, ash curtains streaking sideways past the mast, deck lamps guttering."),
    (96, 159, "Gale peak (gale_peak f96/4.00 s): the gust pins him flat to the ladder, one paw slips and re-grabs; Tuk is blown in a full loop (crow_blown f132/5.50 s), lands on Pao's head once, shakes off, rides the rail down."),
    (160, 239, "Crest (deck_reach f192/8.00 s): over the rim onto the deck, knees down one beat, then up and across toward the seized crank as the wind drops one notch."),
]

LADDER_X, LADDER_Y = 5.4, 1.95     # panda's climbing line (rails at y 2.20)


def _climb_z(t):
    """Feet height on the ladder: rises, holds through the peak gust, crests at f192."""
    if t < 1.0:
        return -6.2
    if t < 4.0:
        return -6.2 + 3.4 * fx.smooth((t - 1.0) * 24.0, 0, 66)
    if t < 6.7:
        return -2.8 + 0.5 * fx.smooth((t - 4.0) * 24.0, 0, 60)
    if t < 8.0:
        return -2.3 + 2.5 * fx.smooth((t - 6.7) * 24.0, 0, 30)
    return 0.2


def _at(t):
    f = t * 24.0
    if f < 184:
        return (LADDER_X, LADDER_Y, _climb_z(t)), 180.0
    u = fx.smooth(f, 184, 22)
    a = np.array((LADDER_X, LADDER_Y, 0.2)); b = np.array((4.55, 1.15, 0.0))
    pos = a * (1 - u) + b * u
    return tuple(pos), moves.turned(180.0, 105.0, u)


def act(t):
    f = t * 24.0
    at, heading = _at(t)
    pose = moves.alive(t, seed=17, calm=0.5)
    pose.update(at=at, heading=heading)
    gust = fx.smooth(f, 20, 30) * (1.0 - fx.smooth(f, 176, 30))
    peak = mf.bump(f, 92, 52)
    # climbing reaches: alternating arms, body pressed to the ladder at the peak
    ph = math.sin(2 * math.pi * (t - 1.0) / 1.5)
    climb = fx.smooth(f, 20, 14) * (1.0 - fx.smooth(f, 184, 14))
    pose["arm_l"] = mf.arm(120 + 22 * ph * climb + 14 * peak, 26, -8, 14)
    pose["arm_r"] = mf.arm(120 - 22 * ph * climb + 14 * peak, 26, 8, 14)
    # the slip at f110: right paw drops and re-grabs
    slip = mf.bump(f, 106, 14)
    pose["arm_r"] = mf.arm(120 - 55 * slip, 26 - 18 * slip, 8, 14)
    pose["bow"] = 16.0 * gust + 10.0 * peak
    pose["crouch"] = 8.0 * gust
    pose["twist"] = 10.0 * peak * math.sin(2 * math.pi * (t - 4.0) * 1.8)
    # legs: waddle by climbed height so steps stay planted on rungs
    walked = max(0.0, _climb_z(t) + 6.2)
    w = acting.waddle(walked * (1.0 / 0.00421) * 0.55, lively=0.75)
    for k in ("foot_l", "foot_r"):
        if k in w:
            pose[k] = w[k]
    pose = moves.face(pose, "effort", 0.65 * gust + 0.3 * peak)
    # crest: knees-down beat, coat shake, walk to the crank stance
    if f > 184:
        crest = moves.alive(t, seed=18)
        u = fx.smooth(f, 184, 22)
        crest.update(at=at, heading=105.0)
        crest["crouch"] = 30.0 * (1.0 - u) * mf.bump(f, 186, 18)
        crest["arm_l"] = mf.arm(24, 16, 0, 10)
        crest["arm_r"] = mf.arm(24, 16, 0, 10)
        pose = acting.blend(pose, crest, fx.smooth(f, 182, 10))
        walk = moves.walk([(4.55, 1.15, 0.0), (2.4, 0.5, 0.0), (0.95, 0.15, 0.0)], t, starts=8.6, speed=0.85, lively=1.0)
        walk.pop("far"); walk.pop("walking", None)
        walk["heading"] = moves.turned(walk["heading"], 168.0, fx.smooth(f, 226, 20))
        pose = acting.blend(pose, walk, fx.smooth(f, 204, 16))
        pose = moves.face(pose, "resolve", fx.smooth(f, 216, 18) * 0.7)
    return pose


def camera(t):
    at, _ = _at(t)
    gust = fx.smooth(t * 24.0, 20, 30) * (1.0 - fx.smooth(t * 24.0, 176, 30))
    shake = fx.shake(t, 0.02 + 0.05 * gust, 8.5, seed=19)
    cam_at = np.array(at, float) + np.array([3.4 + shake[0], -4.4 + shake[1], 1.4 + shake[2]])
    look = np.array(at, float) + np.array([-0.4, 1.0, 0.9])
    return dict(at=tuple(cam_at), look=tuple(look), lens=30)


def dress(stage):
    kept = stage.kept
    kept["scarf"] = props.make_scarf(stage, "s09scarf")
    kept["crow"] = props.make_crow(stage, "s09crow")
    # ash curtains streaking sideways off the mast/deck edge
    kept["streak"] = fx.burst(420, 53, (3.4, 2.2, -0.5), speed=2.2, up=0.15, spread=(2.6, 1.2, 3.4), size=(0.008, 0.022), life=(0.9, 1.8), within=0.5)
    kept["streak_mat"] = stage.paint("s09_ashstreak", "#a29a8a", rough=1.0)


def _crow_pos(t):
    f = t * 24.0
    at, _ = _at(t)
    base = np.array(at, float) + np.array([-0.55, -0.35, 1.55])
    if f < 126:
        return base + np.array([0.0, 0.0, 0.05 * math.sin(2 * math.pi * t * 1.3)])
    if f < 150:
        u = fx.smooth(f, 126, 24)
        loop = np.array([0.9 * math.sin(2 * math.pi * u), -0.4 + 0.5 * math.cos(2 * math.pi * u), 0.45 * math.sin(math.pi * u)])
        return base + loop * (1.0 - u * 0.3)
    if f < 176:
        u = fx.smooth(f, 150, 26)
        on_head = np.array(at, float) + np.array([0.0, 0.06, 1.32])
        return base * (1 - u) + on_head * u
    u = fx.smooth(f, 176, 26)
    on_head = np.array(at, float) + np.array([0.0, 0.06, 1.32])
    rail = np.array((4.7, 1.55, 0.55))
    return on_head * (1 - u) + rail * u


def tick(stage, t):
    kept = stage.kept
    f = t * 24.0
    gust = fx.smooth(f, 20, 30) * (1.0 - fx.smooth(f, 176, 30))
    for obj, lat, lturn, size in kept["scarf"]:
        snap = gust * (0.75 + 0.25 * math.sin(2 * math.pi * t * 3.2))
        stage.hold(obj, "chest", at=(lat[0], lat[1] - 0.02 - 0.12 * snap, lat[2] + 0.16 + 0.12 * snap),
                   turn=(10.0 - 30.0 * snap + lturn[0], 0.0, lturn[2]), size=1.0)
    # streaking ash, looping with the gust's own rhythm
    places, there = fx.fly(kept["streak"], (t % 1.4), pull=0.7, air=0.9)
    if np.any(there):
        drift = places[there] + np.array([-2.2 * gust * (t % 1.4), 0.0, 0.0])
        stage.motes("s09_streaks", drift, fx.fade(kept["streak"], t % 1.4)[there] * (0.3 + gust), material=kept["streak_mat"])
    # Tuk: clings, loops at crow_blown, lands on his head, rides the rail down
    flap = 30.0 * math.sin(2 * math.pi * t * 7.0) * (0.3 + gust)
    if 126 <= f < 176:
        flap = 46.0 * math.sin(2 * math.pi * t * 8.0)
    props.place_group(kept["crow"], at=tuple(_crow_pos(t)), heading=205.0 + 30.0 * math.sin(2 * math.pi * t * 0.8), pitch=-4.0,
                      extra={kept["crow"][4][0].name: ((0, 0, 0), (0, flap, 0)), kept["crow"][5][0].name: ((0, 0, 0), (0, -flap, 0))})