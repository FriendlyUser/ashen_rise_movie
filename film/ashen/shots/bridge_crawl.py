"""S06. The plank bridge over the reservoir crack: snap, stagger, belly-crawl, far side."""
import math

import numpy as np

from kit import acting, fx
from kit.panda import mf

from .. import moves, props

FRAMES = 240
SET = "slope"
CUES = {"bridge_step": 0.0, "plank_snap": 3.0, "crawl_start": 5.0, "far_side": 8.0}
STILLS = (0.8, 3.2, 5.0, 6.8, 9.2)

ACTION = [
    (0, 71, "First steps onto the plank bridge (bridge_step f0), each plank flex-tested, rope rails swaying. Side-on wide; the crack falls away below."),
    (72, 119, "Plank snap (plank_snap f72): the fifth plank breaks under his right foot. Stagger, windmill arms, knee down on sound planks. Tuk lands on the rope rail as anchor."),
    (120, 191, "Belly crawl (crawl_start f120): low on the planks, alternating reach, inching across while the scarf drags behind him."),
    (192, 239, "Far side (far_side f192): stands, stamps the test plank twice in disbelief, one look back across the crack, picks up Skip by the tiller."),
]

DECK_Z = 0.72
BRIDGE_Y = 26.0
SNAP_I = 5            # plank index that breaks (x ~ -2.0)


def _crawl_x(t):
    """Panda's x along the bridge: approach, snap-stop, crawl, stand."""
    if t < 3.0:
        return -8.4 + 4.1 * fx.smooth(t * 24.0, 0, 66)
    if t < 5.0:
        return -4.3
    if t < 8.0:
        return -4.3 + 8.6 * fx.smooth((t - 5.0) * 24.0, 0, 66)
    return 4.3 + 1.1 * fx.smooth((t - 8.0) * 24.0, 0, 20)


def act(t):
    f = t * 24.0
    x = _crawl_x(t)
    pose = moves.alive(t, seed=10, calm=0.7)
    pose.update(at=(x, BRIDGE_Y + 0.25, DECK_Z + 0.06), heading=90.0)
    # approach steps: waddle legs slowed, testing each plank
    if f < 72:
        w = acting.waddle(max(0.0, (x + 8.4)) * (1.0 / 0.00421), lively=0.8)
        for k in ("foot_l", "foot_r", "rock", "twist"):
            if k in w:
                pose[k] = w[k]
        pose["crouch"] = 12.0
        pose["arm_l"] = mf.arm(30, 24, 0, 10)
        pose["arm_r"] = mf.arm(30, 24, 0, 10)
        pose["head_nod"] = 10.0
    # snap stagger f72-f119: windmill, knee down
    stag = mf.bump(f, 70, 46)
    if stag > 0.01 and f < 120:
        pose["crouch"] = 12.0 + 30.0 * stag
        pose["twist"] = 22.0 * stag * math.sin(2 * math.pi * (t - 3.0) * 2.2)
        pose["arm_l"] = mf.arm(70 + 55 * stag * math.sin(2 * math.pi * (t - 3.0) * 2.2), 12, 0, 14)
        pose["arm_r"] = mf.arm(70 - 55 * stag * math.sin(2 * math.pi * (t - 3.0) * 2.2), 12, 0, 14)
        pose = moves.face(pose, "scared", stag * 0.85)
    # belly crawl f120-f191: deep crouch, bowed, alternating reach
    if f >= 112:
        k = fx.smooth(f, 112, 22) * (1.0 - fx.smooth(f, 188, 20))
        if k > 0.01:
            crawl = moves.alive(t, seed=11, calm=0.4)
            crawl.update(at=(x, BRIDGE_Y + 0.25, DECK_Z + 0.06), heading=90.0)
            crawl["crouch"] = 58.0
            crawl["bow"] = 36.0
            crawl["arm_l"] = mf.arm(52 + 26 * math.sin(2 * math.pi * (t - 5.0) * 1.4), 58, 0, 12)
            crawl["arm_r"] = mf.arm(52 - 26 * math.sin(2 * math.pi * (t - 5.0) * 1.4), 58, 0, 12)
            crawl["head_nod"] = -14.0
            crawl = moves.face(crawl, "effort", 0.7)
            pose = acting.blend(pose, crawl, k)
    # far side: stand tall, stamp twice, look back, resolve
    if f >= 186:
        stand = moves.alive(t, seed=12)
        stand.update(at=(x, BRIDGE_Y + 0.25, DECK_Z + 0.06), heading=90.0)
        stamp = mf.bump(f, 196, 10) + mf.bump(f, 214, 10)
        stand["crouch"] = 10.0 * stamp
        stand["squash"] = 0.05 * stamp
        stand["arm_l"] = mf.arm(48, 6, 0, 10)
        stand["arm_r"] = mf.arm(48, 6, 0, 10)
        lookback = fx.smooth(f, 224, 12) * (1.0 - fx.smooth(f, 236, 6))
        if lookback > 0.01:
            stand = moves.look_at(stand, (-7.4, 24.6, 2.1), head=0.85)
            stand["head_yaw"] = stand.get("head_yaw", 0.0) * lookback
        stand = moves.face(stand, "resolve", fx.smooth(f, 200, 24) * 0.7)
        pose = acting.blend(pose, stand, fx.smooth(f, 186, 16))
    return pose


def camera(t):
    x = _crawl_x(t)
    env = mf.bump(t * 24.0, 70, 10)
    shake = tuple(s * env for s in fx.shake(t, 0.05, 11.0, seed=13))
    return dict(at=(x - 0.4 + shake[0], BRIDGE_Y - 5.6 + shake[1], 4.3 + shake[2]),
                look=(x + 0.6, BRIDGE_Y, 0.65), lens=38)


def dress(stage):
    kept = stage.kept
    wood = stage.paint("s06_plank", "#7a5a3c", rough=0.9)
    wood2 = stage.paint("s06_plank2", "#6d4f33", rough=0.92)
    kept["planks"] = []
    for i in range(14):
        px = -6.5 + i * 1.0
        plank = stage.shape("s06_plank%02d" % i, *props.box_mesh(0.94, 1.75, 0.09), material=wood if i % 2 else wood2)
        stage.place(plank, at=(px, BRIDGE_Y, DECK_Z))
        kept["planks"].append(plank)
    kept["crow"] = props.make_crow(stage, "s06crow")
    kept["sled"] = props.make_sled(stage, "s06sled")
    props.place_group(kept["sled"], at=(-8.3, 24.9, 0.76), heading=195.0, pitch=-12.0, roll=8.0)
    kept["scarf"] = props.make_scarf(stage, "s06scarf")
    kept["splinters"] = fx.burst(120, 37, (-1.6, BRIDGE_Y + 0.4, DECK_Z + 0.15), speed=1.4, up=0.8, spread=(0.4, 0.5, 0.1), size=(0.01, 0.03), life=(0.8, 1.6))
    kept["splinter_mat"] = stage.paint("s06_splinter", "#8a6a44", rough=0.95)


def tick(stage, t):
    kept = stage.kept
    f = t * 24.0
    x = _crawl_x(t)
    # plank flex under him; the fifth snaps at f72 and hangs
    for i, plank in enumerate(kept["planks"]):
        px = -6.5 + i * 1.0
        flex = 0.035 * math.exp(-((px - x) ** 2) / 1.4) * (1.0 if f > 120 else 0.6)
        dip = flex
        pitch = 2.2 * math.exp(-((px - x) ** 2) / 1.4)
        if i == SNAP_I:
            snap = fx.smooth(f, 72, 10)
            pitch = -52.0 * snap + pitch * (1.0 - snap)
            dip = 0.9 * snap + flex * (1.0 - snap)
        stage.place(plank, at=(px, BRIDGE_Y, DECK_Z - dip), turn=(0.0, pitch, 0.0))
    # splinters at the snap
    places, there = fx.fly(kept["splinters"], t - 3.0, pull=4.5)
    if np.any(there):
        stage.motes("s06_splinters", places[there], fx.fade(kept["splinters"], t - 3.0)[there], material=kept["splinter_mat"])
    for obj, lat, lturn, size in kept["scarf"]:
        stage.hold(obj, "chest", at=(lat[0], lat[1] - 0.02, lat[2] + 0.20), turn=(8.0 + lturn[0], 0.0, lturn[2]), size=1.0)
    # Tuk: rides the sled tiller, flies to the rail at the snap, hops the rails across
    if f < 70:
        props.place_group(kept["crow"], at=(-8.05, 24.55, 1.55), heading=195.0, pitch=-8.0)
    elif f < 112:
        u = fx.smooth(f, 70, 34)
        pos = np.array((-8.05, 24.55, 1.55)) * (1 - u) + np.array((-1.8, 25.2, 1.98)) * u
        pos[2] += 0.9 * math.sin(math.pi * u)
        flap = 42.0 * math.sin(2 * math.pi * t * 8.0) * u * (1 - u) * 4
        props.place_group(kept["crow"], at=tuple(pos), heading=120.0 * u + 195.0 * (1 - u), pitch=-6.0,
                          extra={kept["crow"][4][0].name: ((0, 0, 0), (0, flap, 0)), kept["crow"][5][0].name: ((0, 0, 0), (0, -flap, 0))})
    else:
        cx = -1.8 + 6.4 * fx.smooth(f, 112, 78)
        hop = 0.10 * abs(math.sin(2 * math.pi * (t - 4.7) * 1.1))
        props.place_group(kept["crow"], at=(cx, 25.2, 1.98 + hop), heading=90.0, pitch=4.0,
                          extra={kept["crow"][4][0].name: ((0, 0, 0), (0, -14.0, 0)), kept["crow"][5][0].name: ((0, 0, 0), (0, 14.0, 0))})