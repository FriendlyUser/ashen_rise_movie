"""The Sky Gate furnace room (S07). Shot moves: flue crank turns, lamp glass lights,
ring answers (kept refs + tick glows). Static dressing carries the cold of twelve years.
"""
from kit import sets

from .. import world

LAMP_AT = (0.9, 0.9, 1.32)                # pilot lamp glass centre, on the stand cradle
RING_AT = (0.9, 0.9, 1.32)
FLUE_CRANK_AT = (-1.4, 1.66, 1.55)        # on the furnace mouth's right cheek, facing -y


def build(stage):
    made = stage.bring(sets.made("ashen/sets/heartfire.sculta"))
    for _o in made.values():
        _o.rotation_mode = "XYZ"   # Sculta parts come quaternion-turned; place() needs Euler
    stage.place(made["flue_crank"], at=FLUE_CRANK_AT, turn=(90.0, 0.0, 0.0))
    stage.place(made["pilot_lamp"], at=LAMP_AT)
    stage.place(made["lamp_ring"], at=RING_AT)
    stage.place(made["kettle2"], at=(2.6, 0.7, 1.66))
    stage.kept["heartfire"] = made
    stage.lamp(at=(0.9, 0.9, 1.45), strength=26, colour="#ffb45e", size=0.12, name="PilotLight")
    stage.panel(at=(1.8, 1.8, 3.9), look=(0.6, 0.6, 0.8), strength=300, colour="#b8c6d4", size=1.6, name="ShaftLight")
    stage.sky("#1c2026")
    stage.air("#262c33", start=4.5, depth=9.0, thick=0.4)
    stage.bloom(0.45)
    return made


VIEWS = {
    "room": dict(at=(0.0, -6.4, 2.0), look=(0, 1.2, 1.1), lens=30, pao=dict(at=(0.2, 0.2, 0.0), heading=10.0)),
    "lamp": dict(at=(2.2, -2.2, 1.5), look=(0.9, 0.9, 1.3), lens=50),
}