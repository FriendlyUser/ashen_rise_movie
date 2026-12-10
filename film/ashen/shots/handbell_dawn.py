"""S16. The other verb, learned: Pao rings. Close, warm -- and, for four beats, funny again."""
import math

import numpy as np

from kit import acting, fx
from kit.panda import mf

from .. import moves, props

FRAMES = 180
SET = "ridge"
CUES = {"bell_lift": 1.5, "first_ring": 3.0, "town_answers": 5.0, "crow_wound": 6.5}
STILLS = (0.8, 3.2, 4.8, 6.8, 7.4)

ACTION = [
    (0, 35, "Close crest three-quarter: the handbell lifted from his belt (bell_lift f36/1.50 s), scarf re-knotted as a keeper's badge, Tuk shoulder-mounted looking down-valley."),
    (36, 71, "First ring (first_ring f72/3.00 s): swing arc, bell swinging with the wrist; below, the town's figures begin up the path."),
    (72, 119, "Three swings building; the valley answers with scattered lantern flashes far below and one thread of kettle steam."),
    (120, 179, "Town crests the ridge base (town_answers continues): figures enter bottom-frame as silhouettes. Coda (crow_wound f156/6.50 s): Pao winds Tuk once from the bell handle; tail-up rattle; both look at the sun. Grown stillness to the cut."),
]

CREST = (-1.0, 1.0, 0.0)
HEADING = 158.0


def _ring_env(f):
    """Ringing envelope: three swings building from f72."""
    return (mf.bump(f, 68, 16) * 0.7 + mf.bump(f, 86, 15) * 0.9 + mf.bump(f, 104, 16) * 1.0)


def act(t):
    f = t * 24.0
    pose = moves.alive(t, seed=25, calm=0.6)
    pose.update(at=CREST, heading=HEADING)
    # lift the bell f30-55, hold high; swings ride the ringing envelope
    lift = fx.smooth(f, 30, 22) * (1.0 - fx.smooth(f, 128, 26))
    ring = _ring_env(f)
    swing = math.sin(2 * math.pi * (t - 3.0) / 0.75) * ring
    pose["arm_r"] = mf.arm(26 + 64 * lift + 22 * swing * lift, 18 + 40 * lift, 0, 10)
    pose["arm_l"] = mf.arm(14, 12, 0, 10)
    pose["head_nod"] = pose.get("head_nod", 0.0) - 8.0 * lift - 4.0 * ring
    pose["twist"] = 7.0 * swing * lift
    pose = moves.face(pose, "happy", 0.55 * lift * (1.0 - ring * 0.5))
    # look down-valley at the answering town, then back to the sun; coda wind with both paws
    if f > 118:
        pose = moves.look_at(pose, (-2.5, -8.0, 0.4), head=0.7)
    if f > 150:
        wind = fx.smooth(f, 152, 14) * (1.0 - fx.smooth(f, 172, 10))
        pose["arm_l"] = mf.arm(20 + 34 * wind, 44 * wind, -8 * wind, 12)
        pose["arm_r"] = mf.arm(26 + 30 * wind, 40 * wind, 8 * wind, 12)
        pose["head_nod"] = pose.get("head_nod", 0.0) + 10.0 * wind
        pose = moves.face(pose, "tender", wind * 0.8)
    return pose


def camera(t):
    return dict(at=(2.0, -3.1, 1.55), look=(-0.9, 1.3, 0.95), lens=46)


def dress(stage):
    kept = stage.kept
    kept["bell"] = props.make_handbell(stage, "s16bell")
    kept["scarf"] = props.make_scarf(stage, "s16scarf")
    kept["crow"] = props.make_crow(stage, "s16crow")
    kept["key"] = props.make_key(stage, "s16key")
    kept["figures"] = []
    for i in range(4):
        fig = props.make_paper_figure(stage, "s16fig%d" % i, hue="#4a443c" if i % 2 else "#57504a")
        kept["figures"].append(fig)
    kept["flashes"] = []
    for i in range(5):
        mat = stage.paint("s16_flash%d" % i, "#ffca7a", rough=0.6, glow="#ffb45e", glows=0.0)
        dot = stage.shape("s16_flash%d" % i, *props.ball_mesh(0.30), material=mat)
        stage.place(dot, at=(-26.0 + i * 13.0, -30.0 - (i % 2) * 6.0, 1.2))
        kept["flashes"].append(mat)
    kept["steam_mat"] = stage.paint("s16_steam", "#e8e2d2", rough=1.0, see=0.5)


def tick(stage, t):
    kept = stage.kept
    f = t * 24.0
    lift = fx.smooth(f, 30, 22) * (1.0 - fx.smooth(f, 128, 26))
    ring = _ring_env(f)
    swing = math.sin(2 * math.pi * (t - 3.0) / 0.75) * ring
    # handbell in the right paw: belt -> raised -> swinging with the wrist -> lowered
    for obj, lat, lturn, size in kept["bell"]:
        if f < 30 or lift < 0.03:
            stage.hold(obj, "body", at=(lat[0] + 0.30, lat[1] - 0.16, lat[2] - 0.16), turn=(90.0 + lturn[0], 0.0, 0.0), size=1.0)
        else:
            stage.hold(obj, "palm_r", at=(lat[0], lat[1], lat[2] - 0.04),
                       turn=(96.0 + lturn[0] - 34.0 * swing * lift, 0.0, 6.0 * swing * lift), size=1.0)
    for obj, lat, lturn, size in kept["scarf"]:
        stage.hold(obj, "chest", at=(lat[0], lat[1] - 0.02, lat[2] + 0.16), turn=(8.0 + lturn[0], 0.0, lturn[2]), size=1.0)
    # Tuk: shoulder mount; coda winding spins his key from the bell handle
    wind = fx.smooth(f, 154, 10) * (1.0 - fx.smooth(f, 172, 8))
    key_spin = 420.0 * fx.smooth(f, 154, 18)
    crow_at = (CREST[0] + 0.58, CREST[1] + 0.30, 0.30)
    tail_up = fx.smooth(f, 160, 12)
    props.place_group(kept["crow"], at=crow_at, heading=HEADING, pitch=2.0 - 6.0 * tail_up,
                      extra={kept["crow"][4][0].name: ((0, 0, 0), (0, -10.0, 0)), kept["crow"][5][0].name: ((0, 0, 0), (0, 10.0, 0)),
                             kept["crow"][6][0].name: ((0, 0, 0), (0, key_spin, 0)), kept["crow"][7][0].name: ((0, 0, 0), (0, key_spin, 0))})
    # the loose key comes back for the coda winding
    if f > 150:
        props.place_group(kept["key"], at=(crow_at[0] - 0.05, crow_at[1] + 0.12, crow_at[2] + 0.24),
                          heading=HEADING, pitch=80.0, roll=key_spin)
    else:
        props.place_group(kept["key"], at=(CREST[0] + 0.30, CREST[1] - 0.30, 0.32), heading=HEADING, pitch=70.0)
    # town figures crest the ridge base from f120, entering bottom frame
    for i, fig in enumerate(kept["figures"]):
        u = fx.smooth(f, 118 + i * 9, 46)
        y = -7.5 + 5.2 * u
        x = CREST[0] - 1.6 + i * 0.85
        z = 0.55 * u * u
        props.place_group(fig, at=(x, y, z), heading=8.0 + i * 4.0)
    # valley lantern answers: flashes pulse on each swing
    for i, mat in enumerate(kept["flashes"]):
        env = mf.bump(f, 84 + i * 7, 22) * (0.55 + 0.45 * ring)
        stage.glows(mat, strength=0.15 + 3.4 * env)
    # one thread of kettle steam far below, from f96
    if f > 96:
        places, sizes = fx.hang(40, 131, (-9.0, -24.0, 0.8), (-8.2, -23.4, 2.2), t, speed=0.06, size=(0.10, 0.22))
        stage.motes("s16_steam", places, sizes, material=kept["steam_mat"])