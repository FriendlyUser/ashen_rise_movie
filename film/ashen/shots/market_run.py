"""S02. Dawn rounds at a run: stalls, a crate catastrophe, an awning dodge, the vault door."""
import math

import numpy as np

from kit import acting, fx
from kit.panda import METRE, mf

from .. import moves, props

FRAMES = 240
SET = "street"
CUES = {"run_start": 0.0, "crate_hit": 2.5, "awning_dodge": 5.0, "letter_catch": 6.5, "vault_arrive": 7.5}
STILLS = (0.5, 2.5, 4.0, 6.5, 8.5)

ACTION = [
    (0, 59, "Dawn sprint between the awning stalls, letter tube bouncing (run_start f0). Tuk launches from the rack in a corrected arc. Paper backs queue at the rack; no stove smoke anywhere."),
    (60, 119, "Crate stack struck at chest height (crate_hit f60): he belly-catches the loose crate, sets it down spinning in the lane, first letter slips from the tube."),
    (120, 179, "Awning-pole dodge: a full spin under low canvas (awning_dodge f120); he catches the slipped letter mid-spin in his right paw (letter_catch f156). Tuk swoops the correction past his ear."),
    (180, 239, "Vault-door skid stop (vault_arrive f180): dust settle, coat-pats, breath, look up at the wheel. The square goes quiet around him."),
]

PATH = [(-8.5, -1.0, 0.0), (-6.6, 0.1, 0.0), (-4.6, -0.8, 0.0), (-2.6, 0.3, 0.0),
        (-0.6, -0.6, 0.0), (1.4, 0.2, 0.0), (3.4, -0.4, 0.0), (5.2, 0.9, 0.0), (6.7, 3.2, 0.0)]
VAULT_FACE = acting.heading_to((6.7, 3.2, 0.0), (7.6, 5.5, 2.2))


def _walk(t):
    pose = moves.walk(PATH, t, starts=0.0, speed=2.05, eases=0.6, lively=1.65)
    pose.pop("far"); pose.pop("walking", None)
    return pose


def act(t):
    f = t * 24.0
    pose = _walk(t)
    # crate catch at f60: arms up, belly brace, face effort then relief
    catch = mf.bump(f, 54, 26)
    if catch > 0.01:
        pose["arm_l"] = mf.arm(35 + 30 * catch, 68 * catch, 0, 12)
        pose["arm_r"] = mf.arm(35 + 30 * catch, 68 * catch, 0, 12)
        pose = moves.face(pose, "effort", catch * 0.8)
    # the spin dodge f120-f156: heading turns a full circle, then unwinds by walking forward
    spin = mf.ramp(t, 5.0, 0.85)
    if t > 5.0:
        pose["heading"] = pose["heading"] + 360.0 * spin * (1.0 - fx.smooth(f, 170, 20))
        pose["twist"] = pose.get("twist", 0.0) + 24.0 * mf.bump(f, 118, 40)
    # arrival: straighten, pat coat, breathe, look up at the wheel
    arrive = fx.smooth(f, 178, 18)
    if arrive > 0.01:
        still = moves.alive(t, seed=5)
        still.update(at=(6.7, 3.2, 0.0), heading=VAULT_FACE)
        pat = mf.bump(f, 196, 12) + mf.bump(f, 214, 12)
        still["arm_r"] = mf.arm(8 + 34 * pat, 26 + 18 * pat, 0, 10)
        still["arm_l"] = mf.arm(8, 10, 0, 8)
        still = moves.look_at(still, (7.6, 5.5, 2.4), head=0.75)
        still = moves.face(still, "resolve", arrive * 0.6)
        pose = acting.blend(pose, still, arrive)
    return pose


def camera(t):
    p = _walk(t)
    at = np.array(p["at"], float)
    shake = fx.shake(t, 0.012, 9.0, seed=4)
    c_at = at + np.array([shake[0], -4.4 + shake[1], 1.65 + shake[2]])
    return dict(at=tuple(c_at), look=tuple(at + np.array([0.0, 0.7, 0.75])), lens=35)


def dress(stage):
    kept = stage.kept
    made = kept["street"]
    kept["awning_a"] = made["awning_a"]; kept["awning_b"] = made["awning_b"]; kept["awning_c"] = made["awning_c"]
    kept["crate_loose"] = made["crate_loose"]
    kept["tube"] = props.make_tube(stage, "s02tube")
    kept["scarf"] = props.make_scarf(stage, "s02scarf")
    kept["letter"] = props.make_letter(stage, "s02letter")
    kept["crow"] = props.make_crow(stage, "s02crow")
    # paper queue at the rack (backs to camera): three silhouettes with broom and basket shapes
    for i, (x, y) in enumerate(((-8.2, -1.6), (-7.5, -1.75), (-6.8, -1.6))):
        fig = props.make_paper_figure(stage, "s02queue%d" % i, hue="#57504a" if i else "#4a443c")
        props.place_group(fig, at=(x, y, 0.0), heading=185.0 + i * 6)
    broom = props.make_broom(stage, "s02broom")
    props.place_group(broom, at=(-6.55, -1.85, 0.0), heading=200.0, pitch=6.0)


def tick(stage, t):
    kept = stage.kept
    f = t * 24.0
    # awnings flap in the morning draught, harder as he passes under
    p = _walk(t)
    px = p["at"][0]
    for i, (key, cx) in enumerate((("awning_a", -5.2), ("awning_b", -0.6), ("awning_c", 3.9))):
        near = math.exp(-((px - cx) ** 2) / 3.0)
        flap = 3.0 * math.sin(2 * math.pi * t * 1.7 + i * 1.9) * (0.4 + near)
        stage.place(kept[key], turn=(24.0 + flap, 0.0, 0.0))
    # loose crate: struck at f60, spun and slid aside, then still
    slide = fx.smooth(f, 60, 30)
    ang = 300.0 * fx.smooth(f, 60, 34)
    stage.place(kept["crate_loose"], at=(-3.3 + 0.55 * slide, 0.9 - 0.35 * slide, 0.29), turn=(0.0, 0.0, ang))
    # letter: slips at f66, falls spinning, caught f156 to his right paw
    if f < 66:
        for obj, lat, lturn, size in kept["letter"]:
            stage.hold(obj, "body", at=(lat[0] + 0.28, lat[1] - 0.28, lat[2] + 0.35), turn=(20.0 + lturn[0], 0.0, 0.0), size=1.0)
    elif f < 156:
        u = fx.smooth(f, 66, 88)
        fall = u * u
        cx, cy = p["at"][0] - 0.4, p["at"][1] - 0.75
        props.place_group(kept["letter"], at=(cx, cy, 1.15 - 0.85 * fall), heading=90.0 * u, pitch=40.0 * math.sin(2 * math.pi * u * 2))
    else:
        for obj, lat, lturn, size in kept["letter"]:
            stage.hold(obj, "palm_r", at=(lat[0], lat[1], lat[2] - 0.02), turn=(70.0 + lturn[0], 0.0, 0.0), size=1.0)
    # tube and scarf worn throughout
    for obj, lat, lturn, size in kept["tube"]:
        stage.hold(obj, "body", at=(lat[0], lat[1] + 0.30, lat[2] + 0.18), turn=(18.0 + lturn[0], 0.0, 0.0), size=1.0)
    for obj, lat, lturn, size in kept["scarf"]:
        stage.hold(obj, "chest", at=(lat[0], lat[1] - 0.02, lat[2] + 0.16), turn=(8.0 + lturn[0], 0.0, lturn[2]), size=1.0)
    # Tuk: launches from the rack, trails Pao with two corrective swoops
    lag = _walk(max(0.0, t - 0.55))
    launch = fx.smooth(f, 8, 26)
    base = np.array((-7.4, -0.7, 1.6))
    trail = np.array(lag["at"], float) + np.array([-0.5, 0.85, 1.75 + 0.16 * math.sin(2 * math.pi * t * 2.2)])
    pos = base * (1 - launch) + trail * launch
    swoop = mf.bump(f, 118, 30) * 0.7 + mf.bump(f, 200, 22) * 0.5
    pos = pos + np.array([0.0, -0.55 * swoop, -0.45 * swoop])
    flap = 38.0 * math.sin(2 * math.pi * t * 7.0) * (0.35 + 0.65 * launch)
    props.place_group(kept["crow"], at=tuple(pos), heading=lag["heading"] + 12.0 * math.sin(2 * math.pi * t * 0.9),
                      pitch=-6.0 + 8.0 * swoop,
                      extra={kept["crow"][4][0].name: ((0, 0, 0), (0, flap, 0)), kept["crow"][5][0].name: ((0, 0, 0), (0, -flap, 0))})