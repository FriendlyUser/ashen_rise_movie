"""S01. Bell 1: the rope drops, Pao wakes tangled, rings the dawn bell by hand, and runs."""
import math

import numpy as np

from kit import acting, fx
from kit.panda import mf

from .. import moves, props

FRAMES = 240
SET = "loft"
CUES = {"bell_rope": 0.0, "startle": 1.0, "tangle_hop": 3.0, "rope_pull": 5.0, "bag_grab": 8.0, "loft_exit": 9.0}
STILLS = (0.3, 1.2, 3.0, 5.5, 8.5)
CELL = 2.4

ACTION = [
    (0, 47, "Dawn bell tolls once; rope end swings down beside the cot. Pao sleeps curled in the scarf, then sits bolt upright (startle f24), ears up."),
    (48, 119, "Rope loop catches his ear (tangle_hop f72). Hop-spin across the loft, rocking chair decoyed, lands sitting hard and untangles by going still."),
    (120, 191, "He plants his feet and pulls the rope hand over hand (rope_pull f120); bell answers above, dust shakes from the beam, scarf falls from the peg and he catches it one-pawed."),
    (192, 239, "Satchel grab (bag_grab f192), letter tube to his back, one head-turn to the tide-table's red X, exit right past camera (loft_exit f216); empty loft holds, chair still rocking."),
]

COT = (-2.35, 0.7, 0.62)
ROPE_BASE = (-0.55, 1.15, 0.0)
DOOR = (2.9, -0.3, 0.0)


def _sleep(t):
    pose = dict(moves.alive(t, seed=1), **moves.lying(1.0))
    pose = moves.face(pose, "asleep", 0.85)
    pose.update(at=COT, heading=90.0)
    return pose


def _stand_at(t, at, heading=0.0):
    pose = moves.alive(t, seed=2)
    pose.update(at=at, heading=heading)
    return pose


def act(t):
    f = t * 24.0
    # asleep -> startled upright over f24-f48
    wake = fx.smooth(f, 24, 24)
    pose = acting.blend(_sleep(t), _stand_at(t, (-1.7, 0.45, 0.0)), wake)
    pose = moves.face(pose, "scared", wake * (1.0 - fx.smooth(f, 60, 24)) * 0.9)
    if f < 48:
        return pose
    # tangle hop: small hops toward the rope, ear caught
    path = [(-1.7, 0.45, 0.0), (-1.25, 0.8, 0.0), (-0.85, 0.95, 0.0), (-0.6, 1.15, 0.0)]
    hop_pose = moves.walk(path, t, starts=2.0, speed=0.55, lively=1.5)
    walked = hop_pose.pop("far"); hop_pose.pop("walking", None)
    thunk = mf.bump(f, 84, 20) + mf.bump(f, 104, 16)
    hop_pose["head_tilt"] = hop_pose.get("head_tilt", 0.0) + 14.0 * mf.bump(f, 66, 30)
    hop_pose["arm_r"] = mf.arm(95 * mf.bump(f, 62, 44) + 20, 25, 10, 18)
    k = fx.smooth(f, 112, 16)
    pose = acting.blend(pose, hop_pose, max(k, fx.smooth(f, 48, 20)))
    pose.update(at=tuple(pose["at"]))
    if f < 120:
        # settle sitting hard, then rise to pull
        sit = dict(mf.sitting(), yaw=0.0)
        sit_pose = moves.alive(t, seed=3)
        sit_pose.update({kk: sit[kk] for kk in ("crouch", "plump", "foot_l", "foot_r") if kk in sit})
        sit_pose.update(at=(pose["at"][0], pose["at"][1], 0.0), heading=180.0)
        rise = fx.smooth(f, 104, 16)
        pose = acting.blend(pose, sit_pose, mf.bump(f, 100, 18) * (1.0 - rise))
        pose = acting.blend(pose, _stand_at(t, ROPE_BASE, heading=180.0), rise)
        pose["squash"] = pose.get("squash", 0.0) + 0.06 * thunk
        return pose
    # rope pull, f120-f191: hand-over-hand, head up at the bell, scarf catch at f156
    pull = _stand_at(t, ROPE_BASE, heading=180.0)
    ph = math.sin(2 * math.pi * (t - 5.0) / 0.9)
    pull["arm_l"] = mf.arm(115 + 28 * ph, 35, 0, 12)
    pull["arm_r"] = mf.arm(115 - 28 * ph, 35, 0, 12)
    pull["bow"] = 9.0 + 4.0 * ph
    pull["head_nod"] = -18.0 - 3.0 * ph
    catch = mf.bump(f, 150, 14)
    if catch > 0.01:
        pull = moves.face(pull, "happy", catch * 0.5)
    pose = acting.blend(pose, pull, fx.smooth(f, 116, 10))
    if f < 192:
        return pose
    # grab bag, glance at table, run out right
    run = moves.walk([ROPE_BASE, (-0.2, 0.6, 0.0), (1.1, 0.1, 0.0), DOOR], t, starts=8.0, speed=1.25, lively=1.45)
    run.pop("far"); run.pop("walking", None)
    run = moves.look_at(run, (-2.2, 3.2, 1.35), head=0.7)
    pose = acting.blend(pose, run, fx.smooth(f, 190, 12))
    pose = moves.face(pose, "resolve", fx.smooth(f, 200, 20) * 0.7)
    return pose


def camera(t):
    k = fx.smooth(t, 0.0, 9.0)
    at = fx.mix((0.5, -5.4, 1.55), (0.15, -4.7, 1.45), k)
    return dict(at=at, look=(-0.35, 0.9, 1.0), lens=32)


def dress(stage):
    kept = stage.kept
    made = kept["loft"]
    kept["bell"] = made["bell"]; kept["rope"] = made["rope"]; kept["rocker"] = made["rocker"]
    # tide-table paper on the back wall, red X
    paper = stage.paint("s01_table_paper", "#e8ddc4", rough=0.95)
    red = stage.paint("s01_table_red", "#c93a2e", rough=0.9)
    _, tris = props.box_mesh(0.72, 0.03, 0.95)
    table = stage.shape("s01_tidetable", *props.box_mesh(0.72, 0.03, 0.95), material=paper)
    stage.place(table, at=(-2.2, 3.22, 1.35), turn=(0.0, 0.0, 29.0))
    for i, rz in enumerate((38.0, -38.0)):
        x = stage.shape("s01_x%d" % i, *props.box_mesh(0.30, 0.035, 0.07), material=red)
        stage.place(x, at=(-2.2, 3.18, 1.17), turn=(rz, 0.0, 29.0))
    # keeper wall picture: paper + two flat heads (Grandma and child Pao, crayon-simple)
    pic = stage.shape("s01_picture", *props.box_mesh(0.95, 0.03, 1.1), material=paper)
    stage.place(pic, at=(-2.95, 3.45, 1.85), turn=(0.0, 0.0, 24.0))
    bone = stage.paint("s01_pic_bone", "#d8cfba", rough=0.95)
    dark = stage.paint("s01_pic_dark", "#3a352e", rough=0.95)
    for i, (dx, dz, r) in enumerate(((-0.18, 0.18, 0.20), (0.22, -0.05, 0.14))):
        head = stage.shape("s01_pic_head%d" % i, *props.ball_mesh(r), material=bone)
        stage.place(head, at=(-2.95 + dx * 0.9, 3.39, 1.85 + dz), size=(1.0, 0.25, 1.0))
        ear = stage.shape("s01_pic_ear%d" % i, *props.ball_mesh(r * 0.45), material=dark)
        stage.place(ear, at=(-2.95 + dx * 0.9 - 0.1, 3.39, 1.85 + dz + r * 0.85), size=(1.0, 0.25, 1.0))
    kept["tube"] = props.make_tube(stage, "s01tube")
    for obj, _a, _t, _s in kept["tube"]:
        stage.hide(obj)
    kept["scarf"] = props.make_scarf(stage, "s01scarf")
    kept["dust"] = fx.burst(160, 11, (-0.3, 1.2, 2.9), speed=0.5, up=0.2, spread=(1.4, 0.8, 0.25), size=(0.006, 0.016), life=(1.2, 2.4))
    kept["dust_mat"] = stage.paint("s01_dust", "#cfc8b4", rough=1.0)


def tick(stage, t):
    kept = stage.kept
    f = t * 24.0
    # bell swing answers the pull from f120; rope swings with it, counter-phase
    pull_env = fx.smooth(f, 118, 20) * (1.0 - fx.smooth(f, 200, 30))
    swing = math.sin(2 * math.pi * max(0.0, t - 5.0) / 1.7) * 9.0 * pull_env
    tangle = mf.bump(f, 66, 40) * math.sin(2 * math.pi * (t - 2.75) / 0.8) * 7.0
    stage.place(kept["bell"], turn=(swing, 0.0, 0.0))
    stage.place(kept["rope"], turn=(swing * 0.55 + tangle, 0.0, 0.04 * math.sin(2 * math.pi * t / 2.3)))
    # rocker: decayed rocking, kicked at the startle and stopped when he leaves
    rock = 5.0 * math.exp(-0.5 * max(0.0, t - 2.2)) * math.sin(2 * math.pi * (t - 2.2) / 1.1) if t > 2.2 else 0.0
    stage.place(kept["rocker"], turn=(rock, 0.0, 180.0))
    # tube on his back from the grab (hidden before, never sitting at the origin);
    # scarf is his blanket on the cot until the catch, then worn flat at his neck
    if f >= 186:
        for obj, lat, lturn, size in kept["tube"]:
            stage.hide(obj, False)
            stage.hold(obj, "body", at=(lat[0], lat[1] + 0.30, lat[2] + 0.18), turn=(18.0 + lturn[0], 0.0, 0.0), size=1.0)
    if f < 150:
        props.place_group(kept["scarf"], at=(-2.15, 0.70, 0.66), heading=90.0)
    else:
        for obj, lat, lturn, size in kept["scarf"]:
            stage.hold(obj, "chest", at=(lat[0], lat[1] - 0.02, lat[2] + 0.16), turn=(8.0 + lturn[0], 0.0, lturn[2]), size=1.0)
    # beam dust shaken loose by the pull
    places, there = fx.fly(kept["dust"], t - 5.0, pull=1.1)
    if np.any(there):
        stage.motes("s01_beam_dust", places[there], fx.fade(kept["dust"], t - 5.0)[there], material=kept["dust_mat"])