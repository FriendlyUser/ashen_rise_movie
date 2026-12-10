"""S13. One lantern, then a chain, then a town walking out under a child's lights."""
import math

import numpy as np

from kit import acting, fx
from kit.panda import METRE, mf

from .. import moves, props
from ..sets import slope as slopemod

FRAMES = 240
SET = "slope"
CUES = {"lantern_one": 1.0, "lanterns_chain": 3.0, "sledges_move": 5.0, "vault_lantern_last": 7.5}
STILLS = (1.2, 3.5, 6.0, 9.0)

ACTION = [
    (0, 23, "Empty grey slope, unlit lantern posts planted in S05. The first lantern sparks (lantern_one f24/1.00 s) and steadies, dust haloing in its light."),
    (24, 119, "The chain (lanterns_chain f72/3.00 s): each post lights in sequence down-slope, nearest largest, farthest pinpricks -- a sentence of light written across the flats."),
    (120, 203, "Sledges move (sledges_move f120/5.00 s): paper-figure sledges translate along the slope line under the lanterns, broom-bearer upright at the centre. No faces; the lanterns are the faces."),
    (204, 239, "Last lantern (vault_lantern_last f180/7.50 s): a grey vault lantern lights at the trailing edge -- lit by other hands, lit all the same -- and the convoy goes on off-frame. Hold the lit path."),
]


def act(t):
    return None          # Pao is at the gate; this is the town's wide, lit from his handiwork.


def camera(t):
    k = fx.smooth(t, 0.0, 10.0)
    at = fx.mix((-6.5, -5.0, 10.2), (-6.0, -2.5, 8.6), k)
    look = fx.mix((2.5, -4.0, 8.0), (2.5, 11.0, 3.2), k)
    return dict(at=at, look=look, lens=32)


def _slope_pos(u, x_off=0.0):
    """Point along the terraced slope: u 0 at the crest (y-12, z9) to 1 at the flats foot."""
    y = -12.0 + 33.0 * u
    z = slopemod.ground_z(y + 1.0) + 0.12
    return (x_off, y, z)


def dress(stage):
    kept = stage.kept
    # lantern glass glows per post, lit in sequence by tick
    kept["lantern_mats"] = []
    kept["lantern_glass"] = []
    for i, (y, z) in enumerate(slopemod.LAMP_HEADS):
        mat = stage.paint("s13_lantern%d" % i, "#c9a86a", rough=0.5, glow="#ffb45e", glows=0.0)
        glass = stage.shape("s13_lampglass%d" % i, *props.ball_mesh(0.14), material=mat)
        stage.place(glass, at=(4.6, y, z - 0.34))
        kept["lantern_mats"].append(mat)
    # the trailing vault lantern (grey glass) at the slope's foot
    vmat = stage.paint("s13_vaultlantern", "#9aa0a4", rough=0.5, glow="#ffb45e", glows=0.0)
    vglass = stage.shape("s13_vaultglass", *props.ball_mesh(0.15), material=vmat)
    kept["vault_mat"] = vmat
    # sledge riders: paper figures on simple sledge boxes, staggered
    kept["sledges"] = []
    wood = stage.paint("s13_sledge", "#6d4f33", rough=0.9)
    for i in range(5):
        fig = props.make_paper_figure(stage, "s13fig%d" % i, hue="#4a443c" if i % 2 else "#57504a")
        box = stage.shape("s13_sledge%d" % i, *props.box_mesh(0.72, 1.5, 0.10), material=wood)
        kept["sledges"].append((fig, box))
    kept["broom"] = props.make_broom(stage, "s13broom")
    kept["dust_mat"] = stage.paint("s13_dust", "#b0a892", rough=1.0)


def tick(stage, t):
    kept = stage.kept
    f = t * 24.0
    # lantern chain lights down-slope, each with a spark-up flicker
    for i, mat in enumerate(kept["lantern_mats"]):
        on_at = 24 + i * 13
        u = fx.smooth(f, on_at, 12)
        flick = 0.7 + 0.5 * fx.flicker(t, seed=10 + i, rate=6.0, depth=0.5) if u < 1.0 else 1.0
        stage.glows(mat, strength=4.5 * u * flick)
    # vault lantern last
    vu = fx.smooth(f, 180, 16)
    stage.glows(kept["vault_mat"], strength=3.5 * vu)
    vpos = _slope_pos(0.06, x_off=3.4)
    # (glass placed in dress? place here each frame: cheap and exact)
    stage.place(stage.thing("s13_vaultglass"), at=(3.4, -10.0, slopemod.ground_z(-9.0) + 1.55))
    # sledges: start staggered from f120, glide down the lantern line
    for i, (fig, box) in enumerate(kept["sledges"]):
        start = 104 + i * 14
        u = fx.smooth(f, start, 76)
        along = _slope_pos(u, x_off=-1.2 + 0.55 * i)
        pitch = -12.0 * (1.0 - u * 0.7)
        props.place_group(fig, at=(along[0], along[1] + 0.25, along[2] + 0.12), heading=178.0, pitch=pitch)
        stage.place(box, at=(along[0], along[1], along[2] - 0.02), turn=(pitch, 0.0, 178.0))
        if i == 2 and u > 0.02:
            props.place_group(kept["broom"], at=(along[0] + 0.42, along[1] + 0.30, along[2] + 0.10), heading=172.0, pitch=5.0)
    # ash dust stirred by the first sledge, thin and slow
    if f > 124:
        places, sizes = fx.hang(160, 97, (-2.5, 2.0, 3.5), (2.5, 16.0, 4.5), t, speed=0.10, size=(0.008, 0.02))
        stage.motes("s13_dust", places, sizes * 0.7, material=kept["dust_mat"])