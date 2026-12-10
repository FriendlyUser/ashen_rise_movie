"""S03. From Grandma's overlook: the ash sea, and on it, moving, the Ash Tide."""
import math

import numpy as np

from kit import acting, fx
from kit.panda import mf

from .. import moves, props

FRAMES = 150
SET = "ridge"
CUES = {"overlook_arrive": 0.0, "tide_surge": 3.12, "scarf_lift": 3.75, "turn_run": 4.75}
STILLS = (1.0, 3.2, 4.5, 6.0)
CELL = 3.2

ACTION = [
    (0, 74, "Extreme wide from behind the crest: Pao small on the ridge (overlook_arrive f0), ash flats to the horizon, the Tide wall a slow toppling line at the far foot. He shades his eyes."),
    (75, 113, "Push-in. The Tide surges and speeds (tide_surge f75), its crest toppling; the gust lifts his scarf horizontal (scarf_lift f90). He lowers his shading arm very slowly, reading the tide-table copy in his paw."),
    (114, 149, "One last look at the table, then the turn (turn_run f114): heading flips and he runs down-frame toward town. Camera holds the empty ridge and the advancing wall for the last beat."),
]

CREST = (-1.0, 1.0, 0.0)


def _run(t):
    pose = moves.walk([CREST, (-1.6, -1.8, 0.0), (-2.2, -4.6, 0.0)], t, starts=4.75, speed=1.7, lively=1.5)
    pose.pop("far"); pose.pop("walking", None)
    return pose


def act(t):
    f = t * 24.0
    pose = moves.alive(t, seed=6)
    pose.update(at=CREST, heading=178.0)
    # shade eyes 0-3s, lower slowly 3-4.5
    shade = fx.smooth(f, 4, 20) * (1.0 - fx.smooth(f, 74, 30))
    pose["arm_r"] = mf.arm(18 + 128 * shade, 14 * shade, 0, 14)
    pose["arm_l"] = mf.arm(12, 30 + 18 * fx.smooth(f, 70, 60), 0, 10)
    # gust: ears back, head up into it from f90
    gust = fx.smooth(f, 88, 16)
    pose["ears"] = tuple((e[0] + 10 * gust, e[1] + 8 * gust) for e in pose.get("ears", ((0, 0), (0, 0))))
    pose["head_nod"] = pose.get("head_nod", 0.0) - 9.0 * gust
    pose = moves.face(pose, "worried" if "worried" in moves.FACES else "sad", gust * 0.55)
    # read the table copy f100-113: head down, then run
    read = mf.bump(f, 98, 16)
    pose["head_nod"] = pose.get("head_nod", 0.0) + 12.0 * read
    if f >= 108:
        run = _run(t)
        pose = acting.blend(pose, run, fx.smooth(f, 108, 14))
        pose = moves.face(pose, "resolve", fx.smooth(f, 116, 16) * 0.7)
    return pose


def camera(t):
    k = fx.smooth(t, 0.0, 6.25)
    at = fx.mix((0.4, -8.5, 2.4), (-0.4, -4.2, 1.7), k)
    look = fx.mix((0.0, 12.0, 1.2), (-0.6, 4.0, 1.0), k)
    return dict(at=at, look=look, lens=28)


def _bank_y(t):
    return 56.0 - 4.0 * min(t, 3.12) - 4.4 * (max(0.0, t - 3.12) ** 1.35)


def dress(stage):
    kept = stage.kept
    kept["bank"] = props.make_tide_bank(stage, "s03tide", width=64.0)
    kept["table"] = props.make_letter(stage, "s03table", hue="#e8ddc4")
    kept["scarf"] = props.make_scarf(stage, "s03scarf")
    kept["curtain"] = fx.burst(500, 23, (0, 44, 2.0), speed=1.6, up=0.4, spread=(26, 1.2, 2.6), size=(0.03, 0.10), life=(3.0, 6.0))
    kept["curtain_mat"] = stage.paint("s03_ashcurtain", "#9a9284", rough=1.0)


def tick(stage, t):
    kept = stage.kept
    y = _bank_y(t)
    props.place_group(kept["bank"], at=(0.0, y, -2.2))
    places, there = fx.fly(kept["curtain"], t, pull=0.8, air=0.6)
    if np.any(there):
        shifted = places[there] + np.array([0.0, y - 44.0, 0.0])
        stage.motes("s03_curtain", shifted, fx.fade(kept["curtain"], t)[there], material=kept["curtain_mat"])
    for obj, lat, lturn, size in kept["table"]:
        stage.hold(obj, "palm_l", at=(lat[0], lat[1] - 0.02, lat[2]), turn=(65.0 + lturn[0], 0.0, 0.0), size=1.0)
    for obj, lat, lturn, size in kept["scarf"]:
        lift = fx.smooth(t * 24.0, 88, 16)
        stage.hold(obj, "chest", at=(lat[0], lat[1] - 0.02 - 0.06 * lift, lat[2] + 0.16 + 0.05 * lift),
                   turn=(8.0 + 22.0 * lift + lturn[0], 0.0, lturn[2]), size=1.0)