"""The Sky Gate deck (S09-S11, S14, S17): mast, ladder, crank, crown ring, far ridge.

    gate.sculta   deck, mast, braces, ladder, crank post, cables, crown ring/hub/beacon

Centred parts placed here: crank_wheel and hub_ring at world.CRANK_HUB, facing the
camera. Shots spin the wheel about its axle in tick (props.spin_wheel) and add the
mirror petals, sun disc and beam as shapes.
"""
from kit import sets

from .. import world

CROWN_AT = (0.0, 3.2, 8.55)


def build(stage):
    made = stage.bring(sets.made("ashen/sets/gate.sculta"))
    for _o in made.values():
        _o.rotation_mode = "XYZ"   # Sculta parts come quaternion-turned; place() needs Euler
    stage.place(made["crank_wheel"], at=world.CRANK_HUB, turn=(90.0, 0.0, 0.0))
    stage.place(made["hub_ring"], at=(world.CRANK_HUB[0], world.CRANK_HUB[1] - 0.16, world.CRANK_HUB[2]), turn=(90.0, 0.0, 0.0))
    hub_m = stage.paint("hub_ring_metal", "#33555e", rough=0.5, metal=0.6, glow="#39e6ff", glows=0.08)
    made["hub_ring"].data.materials.clear()
    made["hub_ring"].data.materials.append(hub_m)
    stage.kept["gate"] = made
    stage.sun(at=(8.0, -4.0, 10.0), strength=2.6, colour="#ccd2d9", soft=1.8, name="AshSun")
    stage.panel(at=(-5.0, -7.0, 6.0), look=(0, 3, 2.0), strength=360, colour="#aeb9c6", size=7.0, name="GateFill")
    stage.sky(world.SKY_ASH, strength=0.9)
    stage.air("#6e7276", start=10.0, depth=26.0, thick=0.5)
    stage.bloom(0.4)
    return made


VIEWS = {
    "deck": dict(at=(0.0, -11.0, 4.2), look=(0, 2.5, 2.6), lens=28, pao=dict(at=(0, 0.4, 0.0), heading=175.0)),
    "crown": dict(at=(3.5, -6.0, 6.5), look=(0, 3.2, 8.4), lens=40),
}