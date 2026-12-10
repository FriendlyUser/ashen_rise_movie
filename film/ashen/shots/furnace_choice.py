"""S07. The furnace room: the pilot lamp, the scarf decision, the third breath catches."""
import math

import numpy as np

from kit import acting, fx
from kit.panda import mf

from .. import moves, props
from ..sets import heartfire as hfset

FRAMES = 300
SET = "heartfire"
CUES = {"flue_open": 1.5, "scarf_unwrap": 4.0, "first_flame": 6.25, "third_breath_catch": 8.25, "lamp_steady": 10.0}
STILLS = (1.0, 3.0, 5.0, 6.5, 9.0)
CELL = 2.0

ACTION = [
    (0, 35, "Cold furnace room, frost on the pilot lamp glass. Pao kneels and scrapes the frost clear with a paw edge; his breath fogs. The lamp ring is dark."),
    (36, 95, "Flue opens (flue_open f36); he lays the good-wood armful and the tinder with both-paw care. The cold kettle tick-ticks once on its shelf, unfired."),
    (96, 149, "The scarf decision (scarf_unwrap f96): unwraps Grandma's scarf and holds it over the flue collar in her shape -- a full beat too long -- then lowers it, pats it flat, and re-knots it at his own neck. Inheritance is carried, not fuel."),
    (150, 197, "First flame (f150/6.25 s): the tinder catches small, leaning toward his staying paw. His face is lit warm for the first time in the film; he breathes slower and does not look away."),
    (198, 299, "Third-breath catch (f198/8.25 s): the lamp steadies, the cyan ring answers faintly with the flame, Tuk settles. He stands slowly (lamp_steady f240/10.00 s), takes the sled, looks up the stair shaft, and exits up."),
]

KNEEL = (0.75, -0.15, 0.0)
FACES_LAMP = acting.heading_to(KNEEL, hfset.LAMP_AT)
COLLAR = (-0.5, 1.05, 1.60)  # on the flue pipe, above-left of the lamp from camera


def act(t):
    f = t * 24.0
    pose = moves.alive(t, seed=14, calm=0.6)
    pose.update(at=KNEEL, heading=FACES_LAMP)
    pose["crouch"] = 34.0
    pose["bow"] = 14.0
    # frost scrape f0-35: right paw small circles at the glass
    scrape = 1.0 - fx.smooth(f, 30, 12)
    if scrape > 0.01:
        pose["arm_r"] = mf.arm(52 + 16 * scrape * math.sin(2 * math.pi * t * 2.2), 58, 0, 12)
        pose["arm_l"] = mf.arm(18, 30, 0, 10)
        pose = moves.look_at(pose, hfset.LAMP_AT, head=0.8)
    # wood laying f36-95: both paws forward-down, careful
    lay = mf.bump(f, 36, 60)
    if lay > 0.01:
        pose["arm_l"] = mf.arm(20 + 28 * lay, 44 * lay, 0, 10)
        pose["arm_r"] = mf.arm(20 + 28 * lay, 44 * lay, 0, 10)
        pose["bow"] = 14.0 + 12.0 * lay
    # scarf lift f96-132 (right paw high at the collar), hold, lower f132-149
    lift = fx.smooth(f, 98, 18) * (1.0 - fx.smooth(f, 130, 18))
    if lift > 0.01:
        pose["arm_r"] = mf.arm(18 + 108 * lift, 30 * lift, 0, 14)
        pose["arm_l"] = mf.arm(18 + 30 * lift, 34 * lift, 0, 12)
        pose["head_nod"] = pose.get("head_nod", 0.0) - 12.0 * lift
        pose["bow"] = pose.get("bow", 0.0) - 8.0 * lift
    # the long stillness f150-197: breath slows, face tender, paw stays by the lamp
    still = fx.smooth(f, 146, 16) * (1.0 - fx.smooth(f, 210, 24))
    if still > 0.01:
        pose["breath"] = 0.45 + 0.18 * math.sin(2 * math.pi * t / 3.6)
        pose["arm_r"] = mf.arm(30, 52, 0, 10)
        pose["arm_l"] = mf.arm(16, 22, 0, 10)
        pose["head_nod"] = pose.get("head_nod", 0.0) + 6.0 * still
        pose = moves.face(pose, "tender", still * 0.8)
    # stand and go up f240-299: rises, looks up the shaft, walks out toward the stair
    if f > 228:
        stand = moves.alive(t, seed=15)
        stand.update(at=KNEEL, heading=FACES_LAMP)
        stand = moves.look_at(stand, (1.8, 1.8, 4.0), head=0.85)
        stand = moves.face(stand, "resolve", 0.6)
        pose = acting.blend(pose, stand, fx.smooth(f, 228, 26))
        walk = moves.walk([KNEEL, (1.5, 1.2, 0.0), (1.9, 2.3, 0.0)], t, starts=10.4, speed=0.75, lively=1.0)
        walk.pop("far"); walk.pop("walking", None)
        pose = acting.blend(pose, walk, fx.smooth(f, 250, 18))
    return pose


def camera(t):
    k = fx.smooth(t, 0.0, 12.5)
    at = fx.mix((2.5, 3.05, 1.95), (2.35, 2.85, 1.9), k)
    look = fx.mix((0.4, 0.7, 1.35), (0.55, 0.8, 1.45), k)
    return dict(at=at, look=look, lens=40)


def dress(stage):
    kept = stage.kept
    made = kept["heartfire"]
    kept["flue_crank"] = made["flue_crank"]
    kept["lamp_glass"] = made["pilot_lamp"]
    kept["ring"] = made["lamp_ring"]
    # flame-lit lamp glass material (tick ramps it), collar stub by the lamp, wood sticks
    flame = stage.paint("s07_flame", "#8a9296", rough=0.4, glow="#ff9440", glows=0.0)
    kept["flame_mat"] = flame
    made["pilot_lamp"].data.materials.clear()
    made["pilot_lamp"].data.materials.append(flame)
    ring_m = stage.paint("s07_ring_metal", "#33555e", rough=0.5, metal=0.6, glow="#39e6ff", glows=0.0)
    kept["ring_mat"] = ring_m
    made["lamp_ring"].data.materials.clear()
    made["lamp_ring"].data.materials.append(ring_m)
    collar_m = stage.paint("s07_collar", "#5a5148", metal=0.6, rough=0.5)
    collar = stage.shape("s07_collar", *props.cyl_mesh(0.15, 0.44, 14), material=collar_m)
    stage.place(collar, at=COLLAR, turn=(38.0, 0.0, 0.0))
    # the pipe the collar sits on, running up-left into the furnace (no floating props)
    from mathutils import Vector as _V
    _a, _b = _V((-0.5, 1.02, 1.42)), _V((-1.3, 2.5, 2.2))
    _pipe = stage.shape("s07_fluepipe", *props.cyl_mesh(0.085, (_b - _a).length, 12), material=collar_m)
    _pipe.location = (_a + _b) / 2
    _pipe.rotation_euler = (_b - _a).to_track_quat("Z", "Y").to_euler()
    kept["sticks"] = []
    wood = stage.paint("s07_stick", "#7a5a3c", rough=0.9)
    for i in range(3):
        st = stage.shape("s07_stick%d" % i, *props.cyl_mesh(0.035, 0.62, 10), material=wood)
        kept["sticks"].append(st)
    kept["scarf"] = props.make_scarf(stage, "s07scarf")
    kept["crow"] = props.make_crow(stage, "s07crow")
    kept["sled"] = props.make_sled(stage, "s07sled")
    kept["breath"] = fx.burst(60, 41, (0.75, 0.35, 0.95), speed=0.12, up=0.35, spread=0.05, size=(0.02, 0.05), life=(0.8, 1.4), within=0.9)
    kept["breath_mat"] = stage.paint("s07_breath", "#cdd6da", rough=1.0, see=0.55)
    try:
        kept["pilot_light"] = stage.thing("PilotLight")
    except Exception:
        kept["pilot_light"] = None


def tick(stage, t):
    kept = stage.kept
    f = t * 24.0
    # flue crank turns at the open
    props.spin_wheel(kept["flue_crank"], 120.0 * fx.smooth(f, 36, 30))
    # sticks: held in arms till f70, laid at the lamp base by f95
    lay = fx.smooth(f, 66, 26)
    for i, st in enumerate(kept["sticks"]):
        held = (0.55, 0.05, 0.85)
        laid = (0.95 + (i - 1) * 0.09, 0.55, 0.10 + 0.05 * (i % 2))
        pos = tuple(held[j] * (1 - lay) + laid[j] * lay for j in range(3))
        if lay < 0.05:
            stage.hold(st, "chest", at=(0.0, -0.30, 0.02 - 0.05 * i), turn=(78.0, 0.0, 8.0 * i), size=1.0)
        else:
            stage.place(st, at=pos, turn=(82.0, 0.0, 90.0 + 14.0 * i))
    # scarf: worn -> held high at the collar (f98-130) -> worn again, re-knotted
    lift = fx.smooth(f, 98, 16) * (1.0 - fx.smooth(f, 130, 18))
    if lift < 0.03:
        for obj, lat, lturn, size in kept["scarf"]:
            stage.hold(obj, "chest", at=(lat[0], lat[1] - 0.02, lat[2] + 0.16), turn=(8.0 + lturn[0], 0.0, lturn[2]), size=1.0)
    else:
        worn = np.array([0.75, 0.05, 1.02])
        collar = np.array(COLLAR) + np.array([0.0, -0.05, 0.12])
        pos = tuple(worn * (1 - lift) + collar * lift)
        props.place_group(kept["scarf"], at=pos, heading=FACES_LAMP, pitch=72.0 * lift)
    # flame: first catch f150, flickers, steadies f198; ring answers faintly
    catch = fx.smooth(f, 150, 20)
    flick = 0.75 + 0.45 * fx.flicker(t, seed=3, rate=5.0, depth=0.45)
    steady = fx.smooth(f, 198, 30)
    strength = catch * (1.6 + 2.6 * flick) * (0.75 + 0.45 * steady)
    stage.glows(kept["flame_mat"], strength=strength * 3.2)
    stage.glows(kept["ring_mat"], strength=0.03 + 1.6 * catch * steady)
    if kept.get("pilot_light") is not None:
        try:
            kept["pilot_light"].data.energy = 20.0 + 150.0 * catch * (0.7 + 0.3 * flick)
        except Exception:
            pass
    # breath fog in the cold, early
    if t < 4.2:
        places, there = fx.fly(kept["breath"], t % 1.1, pull=0.05, air=0.8)
        if np.any(there):
            stage.motes("s07_breathfog", places[there], fx.fade(kept["breath"], t % 1.1)[there] * 1.6, material=kept["breath_mat"])
    # Tuk: shelf -> lamp stand top at the steadying; sled leans by the bench from f240
    hop = fx.smooth(f, 198, 26)
    crow_pos = tuple(np.array((2.6, 0.7, 1.72)) * (1 - hop) + np.array((0.62, 0.55, 1.78)) * hop)
    props.place_group(kept["crow"], at=crow_pos, heading=195.0 + 40.0 * hop, pitch=3.0)
    if f > 246:
        props.place_group(kept["sled"], at=(1.55, -0.55, 0.28), heading=225.0, pitch=-38.0, roll=10.0)