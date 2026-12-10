"""ASHEN RISE: 3,600 frames, seventeen shots, one night and one sunrise.

The story, the cut shot by shot, colours and cues are in STORY.md (the authority); the
world in BACKGROUND.md, the cast in CHARACTERS.md. Every cut falls on a beat of 15 frames
(96 bpm, 240 beats). Frame ranges per shot are tiled in each shot module's ACTION, checked
by validate_script.py and printed by frame_by_frame.py.
"""

TITLE = "ASHEN RISE"
SECONDS = 150
SIZE = (1920, 1080)
SHOTS = (
    "bell_rope_wake",    # S01 240  bell 1: tangled awake, dawn rounds begin
    "market_run",        # S02 240  crates, awnings, cold stoves
    "tide_wall",         # S03 150  the Tide seen from the overlook
    "vault_refusal",     # S04 210  the letter set down
    "sled_slope",        # S05 240  Mara's sled down the terraces
    "bridge_crawl",      # S06 240  plank snap, belly crawl
    "furnace_choice",    # S07 300  the scarf not burned; first flame
    "tower_climb",       # S08 180  the stair, the flask, the grate gust
    "gale_ascent",       # S09 240  the rim ladder in the Tide's breath
    "crow_key",          # S10 180  Tuk gives his key
    "gate_crank",        # S11 240  two heaves, quarter-turn
    "tide_hits_town",    # S12 180  the burial (compass break)
    "light_convoy",      # S13 240  lanterns, then sledges, then the vault's last
    "mirror_open",       # S14 240  petals, beam, the one green beat
    "first_sunrise",     # S15 180  bell twelve; scarf in first light
    "handbell_dawn",     # S16 180  first ring; town answers; crow wound
    "title_rise",        # S17 120  title over the open crown
)

# Finished frames are rendered at 1280x720 and scaled to SIZE in the cut (kit manner).
SHOOT = {"final": dict(size=(1280, 720), samples=8, bounces=3)}

# Title over S17 at frame-left sky, clear of crown and sun, holds to the fade-out.
# Global time: S17 starts at 145.00 s; title_in is its f24 (146.00 s).
TITLES = [
    dict(text="ASHEN RISE", at=146.0, lasts=4.0, fade=(0.75, 0.5),
         font="InterDisplay-ExtraLight.otf", size=0.075, spaced=0.34, x=0.20, y=0.34,
         colour=(246, 244, 238)),
]

# Dissolves carry the run; dips mark night and loss; S10->S11 (grip->heave), S15->S16
# (held scarf -> lifted bell) and S16->S17 are hard cuts on action/colour (STORY.md).
TRANSITIONS = [
    dict(between=("bell_rope_wake", "market_run"), kind="dissolve", duration=0.50),
    dict(between=("market_run", "tide_wall"), kind="dissolve", duration=0.50),
    dict(between=("tide_wall", "vault_refusal"), kind="dip", duration=0.75),
    dict(between=("vault_refusal", "sled_slope"), kind="dip", duration=0.75),
    dict(between=("sled_slope", "bridge_crawl"), kind="dissolve", duration=0.50),
    dict(between=("bridge_crawl", "furnace_choice"), kind="dip", duration=0.75),
    dict(between=("furnace_choice", "tower_climb"), kind="dissolve", duration=0.50),
    dict(between=("tower_climb", "gale_ascent"), kind="dissolve", duration=0.33),
    dict(between=("gale_ascent", "crow_key"), kind="dissolve", duration=0.33),
    dict(between=("gate_crank", "tide_hits_town"), kind="dip", duration=0.75),
    dict(between=("tide_hits_town", "light_convoy"), kind="dissolve", duration=0.50),
    dict(between=("light_convoy", "mirror_open"), kind="dip", duration=0.75),
    dict(between=("mirror_open", "first_sunrise"), kind="dissolve", duration=0.50),
]

FADES = (0.0, 0.5)               # hard open on the bell; gentle out with the title bells
GRAIN = 2
VIGNETTE = 0.35
THUMBNAIL = dict(shot="first_sunrise", t=6.8)