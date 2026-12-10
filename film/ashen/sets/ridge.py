"""The ridge overlook and the town wide, in ash light (S03, S12, S15, S16).

    ridge.sculta   crest, flats, far ridge, miniature town, rocks, grass patch

Shots add: the Tide bank (S03, S12), town window glows (S12), the sun disc and horizon
band (S15). Lighting is the film's cold ash day; S15/S16 warm it in tick (kept panel).
"""
from kit import sets

from .. import world


def build(stage):
    made = stage.bring(sets.made("ashen/sets/ridge.sculta"))
    for _o in made.values():
        _o.rotation_mode = "XYZ"   # Sculta parts come quaternion-turned; place() needs Euler
    stage.kept["ridge"] = made
    stage.sun(at=(9.0, -3.0, 10.0), strength=2.6, colour="#ccd2d9", soft=1.8, name="AshSun")
    panel = stage.panel(at=(-4.0, -7.0, 6.0), look=(0, 6, 0.5), strength=380, colour="#aeb9c6", size=7.0, name="RidgeFill")
    stage.kept["ridge_panel"] = panel
    stage.sky(world.SKY_ASH, strength=0.9)
    stage.air("#707578", start=15.0, depth=48.0, thick=0.34)
    stage.bloom(0.4)
    return made


VIEWS = {
    "crest": dict(at=(0.0, -10.5, 3.0), look=(0, 4, 0.8), lens=28, pao=dict(at=(-1.0, 1.0, 0.0), heading=170.0)),
    "town": dict(at=(0.0, 2.0, 2.6), look=(0, 15.5, -0.8), lens=35),
}