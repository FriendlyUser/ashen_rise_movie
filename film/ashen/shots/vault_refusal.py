"""S04. The vault door: the Council declines, kindly, by dimming. Pao sets the letter down."""
import math

import numpy as np

from kit import acting, fx
from kit.panda import mf

from .. import moves, props

FRAMES = 210
SET = "street"
CUES = {"wheel_turns": 0.0, "letter_presented": 2.0, "faces_dim": 4.0, "letter_set_down": 6.0, "step_back": 7.0}
STILLS = (0.8, 2.0, 4.5, 6.2, 8.0)

ACTION = [
    (0, 47, "The vault wheel turns (wheel_turns f0), the light slit widens. Pao presents the Long Sleep letter with both paws at porthole height (letter_presented f48)."),
    (48, 95, "Paper council faces lit inside the porthole. One hand silhouette rises toward the glass -- and stops, hovering, undecided."),
    (96, 143, "Faces dim one by one (faces_dim f96). Pao's letter lowers to his waist; his ears droop. No slam: a sigh."),
    (144, 209, "He lays the letter on the step and pats it once (letter_set_down f144), steps back two paces (step_back f168), one head-shake, then turns toward the ridge. Last beat holds the empty step."),
]

STAND = (5.5, 3.3, 0.0)
FACES = acting.heading_to(STAND, (7.6, 5.5, 2.3))
STEP_AT = (6.35, 4.35, 0.10)


def _back(t):
    pose = moves.walk([STAND, (5.0, 2.9, 0.0), (4.35, 2.45, 0.0)], t, starts=7.0, speed=0.55, lively=0.8)
    pose.pop("far"); pose.pop("walking", None)
    pose["heading"] = FACES       # he backs away still facing the door
    return pose


def act(t):
    f = t * 24.0
    pose = moves.alive(t, seed=7, calm=0.7)
    pose.update(at=STAND, heading=FACES)
    # present: both arms forward and up, f12-f48, hold, lower f96-f140
    present = fx.smooth(f, 10, 26) * (1.0 - fx.smooth(f, 96, 44))
    pose["arm_l"] = mf.arm(18 + 42 * present, 12 + 52 * present, -6 * present, 10)
    pose["arm_r"] = mf.arm(18 + 42 * present, 12 + 52 * present, 6 * present, 10)
    pose = moves.look_at(pose, (7.6, 5.5, 2.9), head=0.6)
    # hope -> doubt -> grief, in face only
    pose = moves.face(pose, "tender", fx.smooth(f, 8, 30) * (1.0 - fx.smooth(f, 90, 40)) * 0.7)
    pose = moves.face(pose, "sad", fx.smooth(f, 100, 40) * 0.85)
    # set the letter down: bow deep f140-f160
    bow = mf.bump(f, 138, 26)
    pose["bow"] = pose.get("bow", 0.0) + 20.0 * bow
    pose["arm_l"] = mf.arm(pose["arm_l"][0], pose["arm_l"][1] - 14 * bow, 0, 10)
    pose["arm_r"] = mf.arm(pose["arm_r"][0], pose["arm_r"][1] - 14 * bow, 0, 10)
    # head-shake f166-190, then back away and turn to the ridge
    shake = mf.bump(f, 164, 26)
    pose["head_yaw"] = pose.get("head_yaw", 0.0) + 13.0 * shake * math.sin(2 * math.pi * (f - 164) / 13.0)
    if f >= 162:
        pose = acting.blend(pose, _back(t), fx.smooth(f, 162, 18))
        turn = fx.smooth(f, 190, 18)
        pose["heading"] = moves.turned(pose["heading"], 168.0, turn)
        pose = moves.face(pose, "resolve", turn * 0.8)
    return pose


def camera(t):
    k = fx.smooth(t, 0.0, 8.75)
    at = fx.mix((5.6, -3.0, 1.7), (5.8, -2.2, 1.65), k)
    return dict(at=at, look=(6.7, 4.3, 1.8), lens=40)


def dress(stage):
    kept = stage.kept
    made = kept["street"]
    kept["wheel"] = made["vault_wheel"]
    kept["letter"] = props.make_letter(stage, "s04letter")
    kept["scarf"] = props.make_scarf(stage, "s04scarf")
    # council paper faces behind the porthole: pale ovals on glow mats, dimmed in tick
    kept["faces"] = []
    for i, dx in enumerate((-0.34, 0.0, 0.34)):
        mat = stage.paint("s04_face%d" % i, "#d9cdb2", rough=0.95, glow="#ffca7a", glows=0.0)
        face = stage.shape("s04_face%d" % i, *props.ball_mesh(0.17), material=mat)
        stage.place(face, at=(7.6 + dx, 5.43, 3.05 + (0.05 if i == 1 else 0.0)), size=(1.0, 0.22, 1.25))
        kept["faces"].append(mat)
    # the hovering hand: flattened palm shape behind glass
    hand_m = stage.paint("s04_hand", "#d9cdb2", rough=0.95, glow="#ffca7a", glows=0.0)
    kept["hand_mat"] = hand_m
    hand = stage.shape("s04_hand", *props.ball_mesh(0.13), material=hand_m)
    kept["hand"] = hand
    stage.place(hand, at=(7.55, 5.47, 2.72), size=(1.1, 0.22, 1.5))
    kept["slit_mat"] = stage.thing("vault_slit").data.materials[0] if "vault_slit" in [o.name for o in stage.scene.objects] else None


def tick(stage, t):
    kept = stage.kept
    f = t * 24.0
    # wheel turns once at the open, then still
    props.spin_wheel(kept["wheel"], 75.0 * fx.smooth(f, 0, 36))
    # slit widens in glow as the wheel turns, narrows as faces dim
    slit = 0.4 + 2.6 * fx.smooth(f, 0, 36) * (1.0 - 0.55 * fx.smooth(f, 96, 60))
    try:
        stage.glows("vault_slit", strength=slit)
    except Exception:
        pass
    # hand rises, hovers undecided, sinks (f48-f140)
    rise = fx.smooth(f, 52, 30) * (1.0 - fx.smooth(f, 118, 26))
    stage.place(kept["hand"], at=(7.55, 5.47, 2.72 + 0.30 * rise))
    stage.glows(kept["hand_mat"], strength=2.2 * rise)
    # faces dim one by one from f96
    for i, mat in enumerate(kept["faces"]):
        on = 1.0 - fx.smooth(f, 96 + i * 17, 20)
        stage.glows(mat, strength=0.15 + 2.4 * on)
    # letter: both paws until the set-down, then on the step, flat
    if f < 144:
        for obj, lat, lturn, size in kept["letter"]:
            stage.hold(obj, "chest", at=(lat[0], lat[1] - 0.34, lat[2] + 0.05), turn=(75.0 + lturn[0], 0.0, 0.0), size=1.0)
    else:
        props.place_group(kept["letter"], at=STEP_AT, heading=FACES + 8.0, pitch=-84.0)
    for obj, lat, lturn, size in kept["scarf"]:
        stage.hold(obj, "chest", at=(lat[0], lat[1] - 0.02, lat[2] + 0.16), turn=(8.0 + lturn[0], 0.0, lturn[2]), size=1.0)