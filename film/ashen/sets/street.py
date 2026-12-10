"""The market square (S02) and vault wall (S04), with cold morning light.

    street.sculta   houses, stalls, awnings, crates, rack, vault door/wheel/slit/port

Centred parts placed here: the three awnings (shots flap them in tick), the loose crate
(S02 spins it), the vault wheel (S04 turns it), the light slit (S04 steps its glow).
"""
from kit import sets

from .. import world

VAULT_DOOR_AT = (7.6, 5.55, 2.2)          # on the vault block's square-facing (-y) face
VAULT_WHEEL_AT = (7.6, 5.40, 2.2)
VAULT_SLIT_AT = (7.6, 5.42, 3.55)
VAULT_PORT_AT = (7.6, 5.42, 3.02)


def build(stage):
    made = stage.bring(sets.made("ashen/sets/street.sculta"))
    for _o in made.values():
        _o.rotation_mode = "XYZ"   # Sculta parts come quaternion-turned; place() needs Euler
    stage.place(made["awning_a"], at=(-5.2, 2.15, 2.28), turn=(24.0, 0.0, 0.0))
    stage.place(made["awning_b"], at=(-0.6, 2.55, 2.28), turn=(24.0, 0.0, 0.0))
    stage.place(made["awning_c"], at=(3.9, 2.35, 2.28), turn=(24.0, 0.0, 0.0))
    stage.place(made["crate_loose"], at=(-3.3, 0.9, 0.29))
    stage.place(made["vault_door"], at=VAULT_DOOR_AT)
    stage.place(made["vault_wheel"], at=VAULT_WHEEL_AT, turn=(90.0, 0.0, 0.0))
    stage.place(made["vault_slit"], at=VAULT_SLIT_AT)
    stage.place(made["vault_port"], at=VAULT_PORT_AT, turn=(90.0, 0.0, 0.0))
    stage.place(made["kettle"], at=(-0.6, 2.6, 0.96))
    stage.kept["street"] = made
    stage.sun(at=(7.0, -5.0, 9.0), strength=2.4, colour="#c9cfd6", soft=1.6, name="AshSun")
    stage.panel(at=(0.0, -6.0, 5.0), look=(0, 3, 1.0), strength=320, colour="#aeb9c6", size=6.0, name="SkyFill")
    stage.sky(world.SKY_ASH, strength=0.85)
    stage.air("#6a7076", start=9.0, depth=22.0, thick=0.5)
    stage.bloom(0.4)
    return made


VIEWS = {
    "square": dict(at=(0.0, -9.5, 3.2), look=(0, 3.0, 1.2), lens=28, pao=dict(at=(-1.0, 0.5, 0.0), heading=10.0)),
    "vault": dict(at=(4.2, -2.5, 1.9), look=(7.6, 5.5, 2.2), lens=40),
}