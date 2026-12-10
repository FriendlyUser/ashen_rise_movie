"""The ash-sea crossing: terraced sled slope, crack and bridge (S05, S06, S13).

    slope.sculta   terraces, banks, trench, rails, rocks, lantern posts, bridge sign

Terrace tops in this set (for shot paths): y -14..-8.75 z9.0; -8.75..-3.45 z7.7;
-3.45..1.85 z6.4; 1.85..7.15 z5.1; 7.15..12.45 z3.8; 12.45..17.75 z2.5; 17.75..23.05 z1.2.
The bridge deck line is y=26, z=0.72 (banks top z0.7), spanning x -7..7.
"""
from kit import sets

from .. import world

# Lamp head centres (the shots put a glow glass in each): (y, z) per post, x = 4.6.
LAMP_HEADS = ((-11.0, 11.2), (-6.0, 9.9), (-1.0, 8.6), (4.0, 7.3), (9.0, 6.0), (16.0, 4.7))

# Terrace top height as a function of y, for sled/walk paths.
_TERRACES = ((-14.0, 9.0), (-8.75, 9.0), (-8.75, 7.7), (-3.45, 7.7), (-3.45, 6.4),
             (1.85, 6.4), (1.85, 5.1), (7.15, 5.1), (7.15, 3.8), (12.45, 3.8),
             (12.45, 2.5), (17.75, 2.5), (17.75, 1.2), (23.05, 1.2), (23.05, 0.7), (40.0, 0.7))


def ground_z(y):
    """The terrace-top height at y (constant bits, steps at the edges)."""
    z = 0.7
    for edge, height in _TERRACES:
        if y <= edge:
            z = height
            break
    return z


def build(stage):
    made = stage.bring(sets.made("ashen/sets/slope.sculta"))
    for _o in made.values():
        _o.rotation_mode = "XYZ"   # Sculta parts come quaternion-turned; place() needs Euler
    stage.kept["slope"] = made
    stage.sun(at=(8.0, -4.0, 11.0), strength=2.5, colour="#c9cfd6", soft=1.8, name="AshSun")
    stage.panel(at=(-5.0, -8.0, 7.0), look=(0, 8, 2.0), strength=340, colour="#aeb9c6", size=7.0, name="SlopeFill")
    stage.sky(world.SKY_ASH, strength=0.9)
    stage.air("#6e7276", start=11.0, depth=26.0, thick=0.5)
    stage.bloom(0.4)
    return made


VIEWS = {
    "slope": dict(at=(-13.0, -2.0, 7.5), look=(0, 6, 3.5), lens=28, pao=dict(at=(0, -4, 6.4), heading=180.0)),
    "bridge": dict(at=(0.0, 17.5, 3.4), look=(0, 26, 0.4), lens=35),
}