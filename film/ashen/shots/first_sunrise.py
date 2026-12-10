"""S15. Bell twelve, answered by weather: the ash ceiling burns clear and the sun comes up."""
import math

import numpy as np

from kit import acting, fx
from kit.panda import mf

from .. import moves, props

FRAMES = 180
SET = "ridge"
CUES = {"sun_edge": 1.5, "ash_ceiling_burns": 3.5, "twelfth_bell": 5.0, "warmth": 6.25}
STILLS = (0.8, 2.5, 4.5, 6.5, 7.3)
CELL = 2.8

ACTION = [
    (0, 35, "Pre-dawn crest wide: Pao and shoulder-Tuk silhouetted, the mirror beam column distant over the buried town's tower-island."),
    (36, 101, "Sun edge (sun_edge f36/1.50 s): the sun disc rises behind the ridge line, the fill panel warms, the ash band clears from the east (ash_ceiling_burns f84/3.50 s)."),
    (102, 179, "Twelfth bell (f120/5.00 s, score only), then warmth (f150/6.25 s): Pao unties the scarf and holds it out flat in the first direct light of his life -- red against gold, held to the cut."),
]

CREST = (-1.0, 1.0, 0.0)


def act(t):
    f = t * 24.0
    pose = moves.alive(t, seed=24, calm=0.55)
    pose.update(at=CREST, heading=150.0)
    pose = moves.look_at(pose, (2.0, 40.0, 6.0), head=0.8)
    pose = moves.face(pose, "wonder", fx.smooth(f, 40, 40) * 0.8)
    # hold the scarf out flat in the light from f150
    hold = fx.smooth(f, 148, 18)
    if hold > 0.01:
        pose["arm_l"] = mf.arm(30 + 42 * hold, 44 * hold, -6 * hold, 10)
        pose["arm_r"] = mf.arm(30 + 42 * hold, 44 * hold, 6 * hold, 10)
        pose["bow"] = pose.get("bow", 0.0) - 8.0 * hold
        pose["breath"] = 0.4 + 0.2 * math.sin(2 * math.pi * t / 3.8)
    return pose


def camera(t):
    k = fx.smooth(t, 0.0, 7.5)
    at = fx.mix((4.2, -5.2, 1.9), (3.4, -4.4, 1.75), k)
    return dict(at=at, look=(0.2, 3.0, 1.2), lens=40)


def dress(stage):
    kept = stage.kept
    kept["sun"] = [(o, a, tn, (8.0, 0.9, 8.0)) for (o, a, tn, s) in props.make_sun(stage, "s15sun")]
    # no horizon band in the final cut of this shot: the disc + panel warmth carry it
    # (the band box read as a floating billboard in review; see REVIEW.md)
    band_m = stage.paint("s15_band", "#ffe9b8", rough=1.0, glow="#ffe9b8", glows=0.0)
    kept["band_mat"] = band_m
    # the buried town: houses hidden under ash, tower-island remains (S12 continuity)
    ridge_made = stage.kept.get("ridge", {})
    for key in ("town1", "town2", "town3", "town4"):
        if key in ridge_made:
            stage.hide(ridge_made[key])
    kept["scarf"] = props.make_scarf(stage, "s15scarf")
    kept["crow"] = props.make_crow(stage, "s15crow")
    kept["panel"] = stage.kept.get("ridge_panel")


def tick(stage, t):
    kept = stage.kept
    f = t * 24.0
    sun_u = fx.smooth(f, 36, 90) * (0.75 + 0.25 * fx.smooth(f, 120, 40))
    props.place_group(kept["sun"], at=(-12.0, 56.0, -2.0 + 7.5 * sun_u))
    stage.glows("s15sun_glow", strength=1.0 + 3.2 * sun_u)
    stage.glows(kept["band_mat"], strength=2.8 * fx.smooth(f, 70, 60))
    if kept.get("panel") is not None:
        try:
            kept["panel"].data.energy = 380.0 + 1500.0 * sun_u
        except Exception:
            pass
    # scarf: worn, then held out flat toward the sun from f150
    hold = fx.smooth(f, 148, 18)
    if hold < 0.03:
        for obj, lat, lturn, size in kept["scarf"]:
            stage.hold(obj, "chest", at=(lat[0], lat[1] - 0.02, lat[2] + 0.16), turn=(8.0 + lturn[0], 0.0, lturn[2]), size=1.0)
    else:
        worn = np.array([CREST[0] + 0.10, CREST[1] - 0.15, 1.05])
        out = np.array([CREST[0] + 0.35, CREST[1] + 0.62, 0.95])
        pos = tuple(worn * (1 - hold) + out * hold)
        props.place_group(kept["scarf"], at=pos, heading=150.0, pitch=35.0 * hold)
    # Tuk: standing on the mound beside him (off the head), tail up in the warmth
    props.place_group(kept["crow"], at=(CREST[0] + 0.62, CREST[1] + 0.28, 0.30), heading=150.0, pitch=2.0,
                      extra={kept["crow"][4][0].name: ((0, 0, 0), (0, -12.0, 0)), kept["crow"][5][0].name: ((0, 0, 0), (0, 12.0, 0))})