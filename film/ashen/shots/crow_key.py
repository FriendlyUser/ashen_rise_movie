"""S10. The bargain: Tuk gives his winding key to the crank hub. Flight is the price."""
import math

import numpy as np

from kit import acting, fx
from kit.panda import mf

from .. import moves, props
from ..sets import gate as gateset
from .. import world

FRAMES = 180
SET = "gate"
CUES = {"key_offer": 2.0, "key_turns": 4.0, "spring_gives": 5.0, "crank_seated": 6.0}
STILLS = (0.8, 2.5, 4.2, 5.2, 7.0)

ACTION = [
    (0, 47, "Deck face-off at crow height: Tuk hops onto the crank hub, his key spinning down (tick decay). Pao kneels to meet his eyes -- the film's only eye-level framing of boy and toy."),
    (48, 95, "The offer (key_offer f48/2.00 s): Tuk bows, the key separates to the hub face, Pao reaches two-pawed and takes it."),
    (96, 143, "Key turns (key_turns f96/4.00 s): a groaning half-turn, rust dust at the hub; Tuk's wing plates droop as his spring gives (spring_gives f120/5.00 s). He hops down and sits, smaller."),
    (144, 179, "Seated (crank_seated f144/6.00 s): key full home, one pat for the crow. Both look valley-ward at the Tide's far edge. Pao grips the crank and plants his feet."),
]

KNEEL = (0.85, -0.05, 0.0)
FACES = acting.heading_to(KNEEL, world.CRANK_HUB)
HUB_FACE = (world.CRANK_HUB[0], world.CRANK_HUB[1] - 0.30, world.CRANK_HUB[2])


def _crow_hub_pos(t):
    f = t * 24.0
    bow = mf.bump(f, 44, 30) * 16.0
    hop = 0.05 * abs(math.sin(2 * math.pi * t * 1.4)) * (1.0 - fx.smooth(f, 120, 24))
    return (HUB_FACE[0] + 0.10, HUB_FACE[1] - 0.06, HUB_FACE[2] + 0.30 + hop), bow


def act(t):
    f = t * 24.0
    pose = moves.alive(t, seed=20, calm=0.6)
    pose.update(at=KNEEL, heading=FACES)
    pose["crouch"] = 30.0
    pose = moves.look_at(pose, (HUB_FACE[0] + 0.1, HUB_FACE[1], HUB_FACE[2] + 0.3), head=0.85)
    # reach two-pawed for the key f48-f95, hold through the turn with effort
    reach = fx.smooth(f, 48, 24) * (1.0 - fx.smooth(f, 140, 20))
    pose["arm_l"] = mf.arm(26 + 44 * reach, 20 + 40 * reach, -4 * reach, 12)
    pose["arm_r"] = mf.arm(26 + 44 * reach, 20 + 40 * reach, 4 * reach, 12)
    pose = moves.face(pose, "tender", 0.7 * (1.0 - fx.smooth(f, 96, 30)))
    pose = moves.face(pose, "effort", mf.bump(f, 94, 44) * 0.8)
    # pat for the crow f144-160, then grip stance to the end
    pat = mf.bump(f, 142, 18)
    if pat > 0.01:
        pose["arm_r"] = mf.arm(34, 48, 0, 12)
    if f > 150:
        stand = moves.alive(t, seed=21)
        stand.update(at=(0.55, -0.25, 0.0), heading=178.0)
        stand["arm_l"] = mf.arm(66, 34, 0, 12)
        stand["arm_r"] = mf.arm(66, 34, 0, 12)
        stand["crouch"] = 16.0
        stand = moves.face(stand, "resolve", 0.75)
        pose = acting.blend(pose, stand, fx.smooth(f, 150, 20))
    return pose


def camera(t):
    k = fx.smooth(t, 0.0, 7.5)
    at = fx.mix((2.3, -3.9, 1.7), (1.95, -3.3, 1.6), k)
    return dict(at=at, look=(0.45, 0.8, 1.05), lens=42)


def dress(stage):
    kept = stage.kept
    kept["crow"] = props.make_crow(stage, "s10crow")
    kept["key"] = props.make_key(stage, "s10key")
    kept["scarf"] = props.make_scarf(stage, "s10scarf")
    kept["rust"] = fx.burst(90, 67, HUB_FACE, speed=0.7, up=0.4, spread=0.12, size=(0.008, 0.02), life=(0.8, 1.8))
    kept["rust_mat"] = stage.paint("s10_rust", "#8a5a36", rough=1.0)


def tick(stage, t):
    kept = stage.kept
    f = t * 24.0
    # Tuk on the hub, spinning his key down, bowing at the offer; drooped wings after f120
    pos, bow = _crow_hub_pos(t)
    droop = fx.smooth(f, 118, 24)
    seated = fx.smooth(f, 136, 20)
    deck_pos = (0.42, 0.28, 0.17)
    final_pos = tuple(np.array(pos) * (1 - seated) + np.array(deck_pos) * seated)
    key_spin = 340.0 * (1.0 - math.exp(-max(0.0, t) * 0.55)) * (1.0 - fx.smooth(f, 46, 16))
    wing_extra = -6.0 - 30.0 * droop
    props.place_group(kept["crow"], at=final_pos, heading=18.0 + 20.0 * bow * 0.04, pitch=bow - 8.0 * droop,
                      extra={kept["crow"][4][0].name: ((0, 0, 0), (0, wing_extra, 0)),
                             kept["crow"][5][0].name: ((0, 0, 0), (0, -wing_extra, 0)),
                             kept["crow"][6][0].name: ((0, 0, 0), (0, key_spin, 0)),
                             kept["crow"][7][0].name: ((0, 0, 0), (0, key_spin, 0))})
    # the loose key: crow's back -> hub face (f48-72) -> turns in the hub (f96-143)
    if f < 48:
        # still in Tuk's back: ride the crow group position
        kpos = (pos[0], pos[1] + 0.10, pos[2] + 0.20)
        props.place_group(kept["key"], at=kpos, heading=18.0, pitch=90.0)
    elif f < 96:
        u = fx.smooth(f, 48, 24)
        a = np.array((pos[0], pos[1] + 0.10, pos[2] + 0.20)); b = np.array(HUB_FACE)
        props.place_group(kept["key"], at=tuple(a * (1 - u) + b * u), heading=18.0, pitch=90.0 - 20.0 * u)
    else:
        turn = 95.0 * fx.smooth(f, 96, 44)
        props.place_group(kept["key"], at=HUB_FACE, heading=18.0, pitch=70.0, roll=turn)
    # rust dust at the first turn
    places, there = fx.fly(kept["rust"], t - 4.0, pull=3.0)
    if np.any(there):
        stage.motes("s10_rustdust", places[there], fx.fade(kept["rust"], t - 4.0)[there], material=kept["rust_mat"])
    for obj, lat, lturn, size in kept["scarf"]:
        stage.hold(obj, "chest", at=(lat[0], lat[1] - 0.02, lat[2] + 0.16), turn=(8.0 + lturn[0], 0.0, lturn[2]), size=1.0)