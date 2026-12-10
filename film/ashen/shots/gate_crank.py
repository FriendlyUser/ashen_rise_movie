"""S11. Two heaves, one quarter-turn: a child becomes a counterweight until the tower agrees."""
import math

import numpy as np

from kit import acting, fx
from kit.panda import mf

from .. import moves, props
from ..sets import gate as gateset
from .. import world

FRAMES = 240
SET = "gate"
CUES = {"heave_one": 1.5, "heave_two": 4.0, "cables_tension": 6.25, "quarter_turn": 8.0}
STILLS = (0.6, 2.2, 4.8, 8.3, 9.6)

ACTION = [
    (0, 35, "Stance set at the crank: feet wide, scarf tucked, Tuk shoulder-mounted. The lean builds against the seized handles."),
    (36, 95, "Heave one (heave_one f36/1.50 s): whole-body push walking the arc, crank wheel groaning round (tick spin), rust bursting at the hub."),
    (96, 149, "Heave two (heave_two f96/4.00 s): recovery step, second push; cables tauten (tension f150/6.25 s boundary), the crown silhouette above shifts one notch."),
    (150, 239, "Quarter-turn completes (quarter_turn f192/8.00 s): release into a skyward look, the crown beacon answers with one small flash, Tuk rattles wing-burst applause from Pao's shoulder. Grandma's bell tolls once under."),
]

HUB = (world.CRANK_HUB[0], world.CRANK_HUB[1])   # plan position of the axle


def _angle(t):
    """Plan angle (deg) of Pao's stance around the hub: two heaves with a recovery pause."""
    f = t * 24.0
    a1 = -78.0 + 88.0 * fx.smooth(f, 30, 52)          # heave one: -78 -> 10
    a2 = 10.0 + 92.0 * fx.smooth(f, 100, 48)          # heave two: 10 -> 102
    return a2 if f > 100 else a1


def _stance(t):
    ang = math.radians(_angle(t))
    r = 1.02
    x = HUB[0] + r * math.sin(ang)
    y = HUB[1] - r * math.cos(ang)
    heading = 180.0 + math.degrees(ang) * 0.85        # faces the hub, swung by the push
    return (x, y, 0.0), heading


def act(t):
    f = t * 24.0
    at, heading = _stance(t)
    pose = moves.alive(t, seed=22, calm=0.4)
    pose.update(at=at, heading=heading)
    # strain builds through each heave, releases at the quarter-turn
    build1 = fx.smooth(f, 6, 30) * (1.0 - fx.smooth(f, 86, 16))
    build2 = fx.smooth(f, 100, 26) * (1.0 - fx.smooth(f, 184, 20))
    strain = max(build1, build2)
    pose["crouch"] = 10.0 + 26.0 * strain
    pose["bow"] = 10.0 + 16.0 * strain
    pose["twist"] = -12.0 * strain
    pose["arm_l"] = mf.arm(52 + 26 * strain, 52, 0, 12)
    pose["arm_r"] = mf.arm(52 + 26 * strain, 52, 0, 12)
    pose = moves.face(pose, "effort", strain * 0.9)
    # release: skyward look, wonder, breathing
    rel = fx.smooth(f, 186, 22)
    if rel > 0.01:
        pose["head_nod"] = pose.get("head_nod", 0.0) - 26.0 * rel
        pose["arm_l"] = mf.arm(52 - 30 * rel, 52 - 24 * rel, 0, 10)
        pose["arm_r"] = mf.arm(52 - 30 * rel, 52 - 24 * rel, 0, 10)
        pose = moves.face(pose, "wonder", rel * 0.85)
    # stepping legs while walking the arc (by angle travelled)
    travelled = max(0.0, _angle(t) + 78.0) * 0.0178      # metres along the arc
    w = acting.waddle(travelled * (1.0 / 0.00421), lively=0.9)
    for k in ("foot_l", "foot_r"):
        if k in w:
            pose[k] = w[k]
    return pose


def camera(t):
    at, _ = _stance(t)
    k = fx.smooth(t * 24.0, 150, 60)
    cam_at = np.array(at, float) + np.array([2.9 - 0.7 * k, -4.0 + 0.5 * k, 1.65])
    return dict(at=tuple(cam_at), look=(0.0, 1.3, 1.3 + 0.5 * k), lens=38)


def dress(stage):
    kept = stage.kept
    made = kept["gate"]
    kept["wheel"] = made["crank_wheel"]
    kept["crow"] = props.make_crow(stage, "s11crow")
    kept["scarf"] = props.make_scarf(stage, "s11scarf")
    kept["rust"] = fx.burst(140, 71, (world.CRANK_HUB[0], world.CRANK_HUB[1] - 0.25, world.CRANK_HUB[2]), speed=0.8, up=0.5, spread=0.18, size=(0.008, 0.022), life=(0.8, 1.8))
    kept["rust_mat"] = stage.paint("s11_rust", "#8a5a36", rough=1.0)
    kept["beacon_mat"] = made["beacon"].data.materials[0]
    kept["hub_mat"] = made["hub_ring"].data.materials[0]


def tick(stage, t):
    kept = stage.kept
    f = t * 24.0
    # wheel spins with the heaves (same easing family as the stance angle)
    spin = -(_angle(t) + 78.0) * 1.9
    props.spin_wheel(kept["wheel"], spin)
    # rust bursts at each heave's catch
    for name, t0 in (("s11_rust1", 1.5), ("s11_rust2", 4.2)):
        places, there = fx.fly(kept["rust"], t - t0, pull=3.0)
        if np.any(there):
            stage.motes(name, places[there], fx.fade(kept["rust"], t - t0)[there], material=kept["rust_mat"])
    # beacon: dark, one small cyan flash at the quarter-turn, then a soft breathing glow
    flash = mf.bump(f, 190, 16)
    glow = 0.3 + 5.0 * flash + 1.2 * fx.smooth(f, 192, 24)
    stage.glows(kept["beacon_mat"], strength=glow)
    stage.glows(kept["hub_mat"], strength=0.08 + 1.5 * fx.smooth(f, 186, 20))
    # Tuk on the shoulder: clings through the heaves, rattles applause at the flash
    at, heading = _stance(t)
    rad = math.radians(heading)
    right = np.array([math.cos(rad), math.sin(rad), 0.0])
    shoulder = np.array(at, float) + right * 0.22 + np.array([0.0, 0.0, 1.02])
    applause = mf.bump(f, 196, 30)
    flap = 34.0 * math.sin(2 * math.pi * t * 9.0) * applause - 10.0 * (1.0 - applause) * fx.smooth(f, 30, 40)
    props.place_group(kept["crow"], at=tuple(shoulder), heading=heading + 180.0, pitch=4.0,
                      extra={kept["crow"][4][0].name: ((0, 0, 0), (0, flap, 0)), kept["crow"][5][0].name: ((0, 0, 0), (0, -flap, 0))})
    for obj, lat, lturn, size in kept["scarf"]:
        stage.hold(obj, "chest", at=(lat[0], lat[1] - 0.02, lat[2] + 0.16), turn=(8.0 + lturn[0], 0.0, lturn[2]), size=1.0)