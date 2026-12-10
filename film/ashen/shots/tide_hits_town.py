"""S12. The compass break: the Tide comes toward camera into Emberfall and buries the square."""
import math

import numpy as np

from kit import acting, fx
from kit.panda import METRE, mf

from .. import moves, props

FRAMES = 180
SET = "ridge"
CUES = {"tide_crosses_rim": 2.0, "windows_dark": 3.5, "square_buried": 5.5}
STILLS = (0.8, 2.2, 4.0, 6.2)

ACTION = [
    (0, 47, "Extreme wide valley: Emberfall's lit window squares, bell tower centre. The Tide wall topples over the far rim toward camera (tide_crosses_rim f48/2.00 s)."),
    (48, 101, "Windows go dark one by one (windows_dark f84/3.50 s) as the ash foot reaches each street; the tower window is last and lingers."),
    (102, 179, "The square is buried (square_buried f132/5.50 s) in a slow topple; the tower top remains as an island. One town-bell toll under ash, then a held near-silence into the cut."),
]


def _bank_y(t):
    """Bank front position: creeps, then topples in as the burial order proceeds."""
    f = t * 24.0
    y = 40.0 - 5.0 * fx.smooth(f, 0, 48) - 21.5 * fx.smooth(f, 48, 84)
    return y


def act(t):
    return None          # Pao is unseen, far away at the crank: the town's shot alone.


def camera(t):
    k = fx.smooth(t, 0.0, 7.5)
    return dict(at=fx.mix((0.0, -2.0, 3.1), (0.0, 2.5, 3.6), k), look=(0.2, 15.5, -0.6), lens=30)


def dress(stage):
    kept = stage.kept
    # tide bank, height-scaled for the miniature town (houses ~1.6 m, tower tip ~2.3 m)
    bank = props.make_tide_bank(stage, "s12tide", width=30.0)
    kept["bank"] = [(o, (a[0], a[1], a[2] * 0.5), tn, (s[0], s[1], s[2] * 0.5)) for (o, a, tn, s) in bank]
    # lit windows on the miniature fronts (facing -y): positions on town1-4 and the tower
    kept["windows"] = []
    spots = [(-4.5, 14.05, -1.2), (-4.15, 14.05, -1.7), (-1.2, 14.65, -0.95), (2.2, 14.05, -1.25),
             (2.55, 14.05, -1.75), (5.2, 14.4, -1.1), (0.4, 15.9, 0.9)]
    for i, (x, y, z) in enumerate(spots):
        mat = stage.paint("s12_win%d" % i, "#4a3a28", rough=0.6, glow="#ff9440", glows=0.0)
        win = stage.shape("s12_win%d" % i, *props.box_mesh(0.26, 0.05, 0.34), material=mat)
        stage.place(win, at=(x, y, z))
        kept["windows"].append(mat)
    kept["curtain"] = fx.burst(600, 83, (0, 30, 0.5), speed=1.4, up=0.5, spread=(13, 1.5, 2.2), size=(0.03, 0.09), life=(2.5, 5.0))
    kept["curtain_mat"] = stage.paint("s12_ash", "#9a9284", rough=1.0)


def tick(stage, t):
    kept = stage.kept
    f = t * 24.0
    y = _bank_y(t)
    props.place_group(kept["bank"], at=(0.0, y, -2.15))
    # ash curtains spill from the bank's foot as it advances
    places, there = fx.fly(kept["curtain"], t, pull=0.9, air=0.7)
    if np.any(there):
        shifted = places[there] + np.array([0.0, y - 30.0, 0.0])
        stage.motes("s12_curtain", shifted, fx.fade(kept["curtain"], t)[there], material=kept["curtain_mat"])
    # windows darken in burial order; the tower window (last) lingers longest
    for i, mat in enumerate(kept["windows"]):
        off = 52 + i * 9 if i < 6 else 118
        on = 1.0 - fx.smooth(f, off, 14)
        stage.glows(mat, strength=0.05 + 3.2 * on)