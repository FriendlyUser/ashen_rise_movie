"""The Bell Tower loft (S01) and, dressed with its stair, the Sky Gate stair (S08).

    loft.sculta   floor, walls, cot, rocking chair, bell, rope, stairs, grate (placed here)

The centred parts (bell, rope, rocker, grate) are put where the story needs them; shots
move them in tick by replacing their rotation about their own origins.
"""
from kit import sets

from .. import world

# Where the centred parts stand.
BELL_AT = world.LOFT_BELL                 # (0, 1.6, 2.6)
ROPE_AT = (-0.55, 1.15, 2.55)             # beside the cot, hanging to z ~0.25
ROCKER_AT = (1.9, -0.5, 0.0)
GRATE_AT = (2.55, 3.2, 3.15)


def build(stage):
    made = stage.bring(sets.made("ashen/sets/loft.sculta"))
    for _o in made.values():
        _o.rotation_mode = "XYZ"   # Sculta parts come quaternion-turned; place() needs Euler
    stage.place(made["bell"], at=BELL_AT)
    stage.place(made["rope"], at=ROPE_AT)
    stage.place(made["rocker"], at=ROCKER_AT, turn=180.0)
    stage.place(made["grate"], at=GRATE_AT, turn=(-18.0, 0.0, 0.0))
    stage.kept["loft"] = made
    # Cold window light from back-left, warm lantern fill from the pegrail side.
    stage.panel(at=(-1.6, 3.6, 2.3), look=(0, 0, 0.7), strength=270, colour="#b8c4d4", size=1.4, name="LoftWindow")
    stage.lamp(at=(2.4, -0.6, 1.9), strength=85, colour="#ffb45e", size=0.09, name="LoftLamp")
    stage.panel(at=(1.2, -4.5, 2.2), look=(-0.6, 0.8, 0.9), strength=150, colour="#ffe2bb", size=2.6, name="LoftFill")
    # canvas blind over the window's top half (the blue hole reads as sky, not a poster)
    from .. import props as _props
    blind_m = stage.paint("loft_blind", "#c9b995", rough=1.0)
    blind = stage.shape("loft_blind", *_props.box_mesh(1.25, 0.05, 0.72), material=blind_m)
    stage.place(blind, at=(-1.6, 3.98, 2.62), turn=(6.0, 0.0, 0.0))
    stage.sky("#232a33")
    stage.air("#2a3038", start=5.0, depth=10.0, thick=0.35)
    stage.bloom(0.35)
    return made


VIEWS = {
    "room": dict(at=(0.0, -6.2, 1.7), look=(0, 0.8, 1.0), lens=28, pao=dict(at=(-0.6, 0.2, 0.0), heading=15.0)),
    "cot": dict(at=(0.6, -3.4, 1.2), look=(-1.9, 0.7, 0.6), lens=40),
}