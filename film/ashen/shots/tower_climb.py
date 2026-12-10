"""S08. The gate-tower stair: climb, landing rest with a drink, grate gust, up and out."""
import math

import numpy as np

from kit import acting, fx
from kit.panda import mf

from .. import moves, props
from ..sets import loft as loftset

FRAMES = 180
SET = "loft"
CUES = {"stair_enter": 0.0, "landing_pause": 3.0, "gust_at_grate": 5.0, "climb_resume": 6.0}
STILLS = (0.8, 2.5, 4.0, 5.3, 7.0)

ACTION = [
    (0, 71, "Stair enter (f0): waddle up the step path along the back wall, heading into the climb, loft dressed as the gate stair with its grate overhead."),
    (72, 119, "Landing pause (landing_pause f72/3.00 s): sits on the step with a sitting blend, drinks from the flask, breath settles. Tuk corkscrews down past camera to sit beside him."),
    (120, 179, "Grate gust (gust_at_grate f120/5.00 s): the hatch grille flaps, ash sifts down, he tucks the scarf in and resumes faster (climb_resume f144/6.00 s), exiting top-frame."),
]

STAIR = [(-2.6, 2.55, 0.44), (-1.7, 2.85, 0.84), (-0.8, 3.0, 1.24), (0.1, 3.05, 1.64),
         (1.0, 3.05, 2.04), (1.9, 3.0, 2.44), (2.55, 2.9, 2.95)]
LANDING = STAIR[3]


def _climb1(t):
    pose = moves.walk(STAIR[:4], t, starts=0.0, speed=0.52, lively=0.9)
    pose.pop("far"); pose.pop("walking", None)
    return pose


def _climb2(t):
    pose = moves.walk([LANDING] + STAIR[4:], t, starts=6.0, speed=0.62, lively=1.1)
    pose.pop("far"); pose.pop("walking", None)
    return pose


def act(t):
    f = t * 24.0
    pose = _climb1(t)
    pose["head_nod"] = pose.get("head_nod", 0.0) - 8.0     # looking up the stair
    # landing sit f72-f144
    if f > 64:
        sit = dict(mf.sitting(), yaw=0.0)
        sit_pose = moves.alive(t, seed=16, calm=0.5)
        sit_pose.update({k: sit[k] for k in ("crouch", "plump", "foot_l", "foot_r") if k in sit})
        sit_pose.update(at=(LANDING[0], LANDING[1] - 0.28, LANDING[2] - 0.22), heading=195.0)
        sit_pose["breath"] = 0.4 + 0.5 * math.exp(-(t - 3.2) * 0.8) * (0.5 + 0.5 * math.sin(2 * math.pi * (t - 3.2) / 1.1)) if t > 3.2 else 0.6
        drink = mf.bump(f, 88, 20)
        if drink > 0.01:
            sit_pose["arm_r"] = mf.arm(30 + 60 * drink, 40 * drink, 0, 22)
            sit_pose["head_nod"] = sit_pose.get("head_nod", 0.0) - 12.0 * drink
        k = fx.smooth(f, 66, 18) * (1.0 - fx.smooth(f, 138, 16))
        pose = acting.blend(pose, sit_pose, k)
        pose = moves.face(pose, "tender", mf.bump(f, 80, 40) * 0.6)
    # resume climb
    if f > 138:
        pose = acting.blend(pose, _climb2(t), fx.smooth(f, 138, 16))
        pose = moves.face(pose, "resolve", fx.smooth(f, 150, 16) * 0.7)
    # scarf tuck at the gust
    tuck = mf.bump(f, 118, 16)
    if tuck > 0.01:
        pose["arm_l"] = mf.arm(26 + 30 * tuck, 42 * tuck, 0, 14)
    return pose


def camera(t):
    k = fx.smooth(t, 0.0, 7.5)
    at = fx.mix((-1.8, -2.6, 1.15), (-1.2, -2.2, 1.5), k)
    look = fx.mix((0.4, 3.0, 1.25), (1.4, 3.0, 2.2), k)
    return dict(at=at, look=look, lens=35)


def dress(stage):
    kept = stage.kept
    made = kept["loft"]
    kept["grate"] = made["grate"]
    stage.hide(made["bell"]); stage.hide(made["rope"])
    kept["scarf"] = props.make_scarf(stage, "s08scarf")
    kept["crow"] = props.make_crow(stage, "s08crow")
    flask_m = stage.paint("s08_flask", "#7a4a2e", metal=0.5, rough=0.5)
    kept["flask"] = stage.shape("s08_flask", *props.cyl_mesh(0.055, 0.20, 12), material=flask_m)
    kept["sift"] = fx.hang(240, 43, (1.9, 2.4, 1.4), (3.0, 3.4, 2.2), 0.0)
    kept["sift_mat"] = stage.paint("s08_ash", "#b0a892", rough=1.0)


def tick(stage, t):
    kept = stage.kept
    f = t * 24.0
    # grate flaps in the gust from f120
    gust = fx.smooth(f, 118, 20) * (1.0 - fx.smooth(f, 168, 24))
    flap = -18.0 - 16.0 * gust * (0.5 + 0.5 * math.sin(2 * math.pi * t * 3.1))
    stage.place(kept["grate"], turn=(flap, 0.0, 0.0))
    # ash sifts from the grate in the gust
    if gust > 0.02:
        places, sizes = fx.hang(240, 43, (1.9, 2.4, 1.4), (3.0, 3.4, 2.2), t, speed=0.35, size=(0.004, 0.012))
        stage.motes("s08_sift", places, sizes * (0.4 + gust), material=kept["sift_mat"])
    for obj, lat, lturn, size in kept["scarf"]:
        stage.hold(obj, "chest", at=(lat[0], lat[1] - 0.02, lat[2] + 0.16), turn=(8.0 + lturn[0], 0.0, lturn[2]), size=1.0)
    # flask: belt until the drink, lips during, belt after
    drink = mf.bump(f, 86, 24)
    if drink > 0.04:
        stage.hold(kept["flask"], "lips", at=(0.0, -0.05, -0.08), turn=(24.0, 0.0, 0.0), size=1.0)
    else:
        stage.hold(kept["flask"], "body", at=(0.26, -0.10, -0.10), turn=(8.0, 0.0, 0.0), size=1.0)
    # Tuk corkscrews down and lands on the step beside him during the pause
    u = fx.smooth(f, 70, 40)
    ang = (1 - u) * 260.0
    centre = np.array((1.2, 2.2, 2.6)) * (1 - u) + np.array((0.65, 2.62, 1.78)) * u
    spiral = np.array([0.5 * (1 - u) * math.sin(math.radians(ang)), -0.5 * (1 - u) * math.cos(math.radians(ang)), 0.0])
    flap = 40.0 * math.sin(2 * math.pi * t * 8.0) * (1 - u) + 6.0 * u
    props.place_group(kept["crow"], at=tuple(centre + spiral), heading=180.0 + ang * 0.4, pitch=-8.0 * (1 - u),
                      extra={kept["crow"][4][0].name: ((0, 0, 0), (0, flap, 0)), kept["crow"][5][0].name: ((0, 0, 0), (0, -flap, 0))})