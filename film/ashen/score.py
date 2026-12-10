"""ASHEN RISE score: pad bed, Pao's three-note figure, bells counted, ash weather.

Laid on the shots' CUES with film.at(...), so it follows the cut. Bell count (BACKGROUND
section 9): toll 1 at S01, tolls 2-4 under S02-S04, 5-8 thinning through S05-S07, 9-11
through the climb/gale/crank, 12 at S15's twelfth_bell cue; the handbell answers in S16
and the title bells close the count in S17.
"""
import numpy as np

from kit.sound import RATE, Mix, bell, chorus, hiss, note, pad, room, slide, thud, tone

from . import sounds

MASTER = dict(fade_out=0.5, drive=1.2)


def score(film):
    mix = Mix(film.seconds)
    at = film.at

    # --- bed: low pad, thinning to wind alone in Act II, returning warm at the sunrise
    bed = pad([note("A2"), note("E3"), note("C#4")], film.seconds, attack=2.0, release=3.0)
    mix.lay(bed, gain=0.30, name="bed pad")
    warm = pad([note("D3"), note("A3"), note("F#4")], 30.0, attack=3.0, release=3.0)
    mix.lay(warm, at=at("first_sunrise", "sun_edge"), gain=0.32, name="sunrise warmth")

    # --- Grandma's low bell + the counted tolls
    lowbell = bell(note("C3"), 5.0, bright=0.35)
    mix.lay(lowbell, at=at("bell_rope_wake", "bell_rope"), gain=0.5, name="bell 1 (rope wake)")
    for shot, cue, g, nm in (
        ("market_run", "run_start", 0.30, "bell 2 under dawn rounds"),
        ("tide_wall", "tide_surge", 0.42, "bell 3 under the Tide (Grandma's toll)"),
        ("vault_refusal", "wheel_turns", 0.34, "bell 4 vault bell"),
        ("furnace_choice", "first_flame", 0.30, "bells 5-8 pass in the flame glow"),
        ("gale_ascent", "gale_peak", 0.36, "bell 9 in the gale"),
        ("gate_crank", "quarter_turn", 0.46, "bell 11 + Grandma's toll at the turn"),
    ):
        mix.lay(bell(note("C3"), 4.0, bright=0.35), at=at(shot, cue), gain=g, name=nm)
    mix.lay(bell(note("C3"), 5.0, bright=0.4), at=at("first_sunrise", "twelfth_bell"), gain=0.55, name="bell 12")

    # --- Pao's figure (D5-A5-F#5): delivery chime early, handbell late
    tune = chorus([(note(n), 1.2) for n in ("D5", "A5", "F#5")], bell, gap=0.20)
    mix.lay(room(tune, 1.6, wet=0.35), at=at("market_run", "letter_catch"), gain=0.30, pan=0.2, name="Pao figure (chime)")
    mix.lay(room(tune, 1.8, wet=0.4), at=at("handbell_dawn", "first_ring"), gain=0.42, name="Pao figure (handbell)")

    # --- S01 loft: rope creak, flops, chair tick, scarf catch
    mix.lay(sounds.creak(0.8), at=at("bell_rope_wake", "tangle_hop"), gain=0.3, name="rope tangle creak")
    mix.lay(thud(0.22, 85), at=at("bell_rope_wake", 4.6), gain=0.4, name="sitting hard flop")
    mix.lay(sounds.tick_key(0.8), at=at("bell_rope_wake", "rope_pull"), gain=0.25, name="loft ticks under pull")
    mix.lay(bell(note("E6"), 0.5, bright=0.7), at=at("bell_rope_wake", 6.5), gain=0.3, name="scarf catch")

    # --- S02 run: steps panning, crate, canvas, letter
    for k in range(22):
        mix.lay(thud(0.14, 95), at=at("market_run", 0.18 + 0.32 * k), gain=0.30, pan=-0.5 + 0.05 * k, name="run step")
    mix.lay(thud(0.3, 70, drop=0.6), at=at("market_run", "crate_hit"), gain=0.55, name="crate hit")
    mix.lay(sounds.paper(0.25), at=at("market_run", "letter_catch"), gain=0.4, name="letter caught")
    mix.lay(tone(slide(600.0, 180.0, 0.5), 0.5), at=at("market_run", "vault_arrive"), gain=0.35, name="skid stop")

    # --- weather beds per act
    mix.lay(sounds.gust(35.0, seed=1), at=0.0, gain=0.20, name="Act I ash air")
    mix.lay(sounds.gust(47.5, seed=2, lo=250, hi=2000), at=at("furnace_choice", 0.0), gain=0.24, name="Act III gale breath")
    mix.lay(sounds.rumble(6.25, seed=3), at=at("tide_wall", "tide_surge"), gain=0.65, name="Tide rumble far")
    mix.lay(sounds.rumble(7.5, seed=4), at=at("tide_hits_town", 0.0), gain=0.85, name="Tide burial rumble")

    # --- S04 vault: wheel, bell-phone muffle, sigh, paper
    mix.lay(sounds.creak(1.4), at=at("vault_refusal", "wheel_turns"), gain=0.4, name="vault wheel")
    mix.lay(room(bell(note("G3"), 2.5, bright=0.3), 1.2, wet=0.5, dark=1800), at=at("vault_refusal", "faces_dim"), gain=0.35, name="faces dim sigh")
    mix.lay(sounds.paper(0.4), at=at("vault_refusal", "letter_set_down"), gain=0.5, name="letter on step")
    mix.lay(thud(0.16, 90), at=at("vault_refusal", "step_back"), gain=0.3, name="step back")
    mix.lay(thud(0.16, 90), at=at("vault_refusal", "step_back") + 0.55, gain=0.3, name="step back 2")

    # --- S05 sled: scrape from launch to brake, near-miss tick
    mix.lay(sounds.scrape(7.5, seed=5), at=at("sled_slope", "launch"), gain=0.5, name="sled scrape")
    mix.lay(sounds.tick_key(0.5), at=at("sled_slope", "rock_near_miss"), gain=0.3, name="rock tick")

    # --- S06 bridge: creaks, snap, crawl scuffs, stamps
    mix.lay(sounds.creak(1.2), at=at("bridge_crawl", "bridge_step") + 0.8, gain=0.35, name="plank flex")
    mix.lay(sounds.snap(), at=at("bridge_crawl", "plank_snap"), gain=0.8, name="THE snap")
    for k in range(6):
        mix.lay(thud(0.15, 80), at=at("bridge_crawl", "crawl_start") + 0.25 + 0.42 * k, gain=0.28, name="crawl scuff")
    mix.lay(thud(0.2, 75), at=at("bridge_crawl", "far_side") + 0.25, gain=0.45, name="stamp 1")
    mix.lay(thud(0.2, 75), at=at("bridge_crawl", "far_side") + 1.05, gain=0.45, name="stamp 2")

    # --- S07 furnace: scrape, wood, cloth, the catch, roar under the climb opening
    mix.lay(hiss(1.4, seed=6), at=at("furnace_choice", 0.1), gain=0.3, name="frost scrape")
    mix.lay(thud(0.2, 120), at=at("furnace_choice", "flue_open") + 0.5, gain=0.4, name="flue clunk")
    mix.lay(sounds.paper(0.8, seed=7), at=at("furnace_choice", "scarf_unwrap"), gain=0.35, name="scarf cloth")
    mix.lay(hiss(1.6, seed=8), at=at("furnace_choice", "first_flame"), gain=0.35, name="first catch hiss")
    mix.lay(sounds.furnace_roar(4.5, seed=9), at=at("furnace_choice", "third_breath_catch"), gain=0.4, name="lamp roar")

    # --- S08/S09 climb and gale: footsteps up, grate, Tuk tick under wind
    for k in range(7):
        mix.lay(thud(0.14, 88), at=at("tower_climb", 0.3 + 0.38 * k), gain=0.3, name="stair step")
    mix.lay(sounds.tick_key(1.2), at=at("gale_ascent", "crow_blown"), gain=0.35, name="Tuk blown loop")
    mix.lay(sounds.gust(4.0, seed=10, lo=400, hi=3200), at=at("gale_ascent", "gale_peak"), gain=0.5, name="gale peak")

    # --- S10 key: ticks decaying, the turn groan, spring give (a small descending slide)
    mix.lay(sounds.tick_key(1.6, seed=11), at=at("crow_key", 0.2), gain=0.4, name="Tuk key spinning down")
    mix.lay(sounds.creak(1.6), at=at("crow_key", "key_turns"), gain=0.5, name="hub groan")
    mix.lay(tone(slide(880.0, 240.0, 0.9, bend=1.3), 0.9), at=at("crow_key", "spring_gives"), gain=0.4, name="spring gives")

    # --- S11 crank: two creaking heaves, cable shiver, beacon ping
    mix.lay(sounds.creak(2.0), at=at("gate_crank", "heave_one"), gain=0.55, name="heave one")
    mix.lay(sounds.creak(1.8), at=at("gate_crank", "heave_two"), gain=0.6, name="heave two")
    mix.lay(bell(note("E6"), 1.8, bright=0.7), at=at("gate_crank", "quarter_turn"), gain=0.4, name="beacon answer")

    # --- S12 burial: windows out over rumble, one toll, held near-silence (gap by gain)
    for i in range(6):
        mix.lay(thud(0.12, 110), at=at("tide_hits_town", 2.2 + i * 0.38), gain=0.22, name="window out")
    mix.lay(bell(note("C3"), 3.0, bright=0.3), at=at("tide_hits_town", "square_buried"), gain=0.22, name="last town toll, muffled")

    # --- S13 lanterns: clicks down the chain, sledge runners
    for i in range(6):
        mix.lay(sounds.lantern_click(seed=20 + i), at=at("light_convoy", "lantern_one") + i * 0.54, gain=0.45, pan=-0.6 + 0.24 * i, name="lantern %d" % (i + 1))
    mix.lay(sounds.lantern_click(seed=30), at=at("light_convoy", "vault_lantern_last"), gain=0.5, pan=0.55, name="vault lantern last")
    mix.lay(sounds.scrape(4.0, seed=31), at=at("light_convoy", "sledges_move"), gain=0.22, name="sledge runners")

    # --- S14 beam: petals tick apart, beam bloom (soft high pad), grass beat (one pluck)
    for i in range(6):
        mix.lay(sounds.tick_key(0.35, seed=40 + i), at=at("mirror_open", "petal_one") + i * 0.54, gain=0.3, name="petal %d" % (i + 1))
    mix.lay(bell(note("A5"), 5.0, bright=0.5), at=at("mirror_open", "beam_strike"), gain=0.3, name="beam bloom")
    mix.lay(bell(note("F#6"), 1.2, bright=0.6), at=at("mirror_open", "green_catch"), gain=0.35, name="the green beat (one pluck)")

    # --- S16 handbell rings + Tuk coda winding clicks
    for dt, g in ((0.0, 0.45), (0.75, 0.5), (1.5, 0.55)):
        mix.lay(bell(note("D6"), 1.6, bright=0.65), at=at("handbell_dawn", "first_ring") + dt, gain=g, name="handbell ring")
    mix.lay(sounds.tick_key(1.0, seed=51), at=at("handbell_dawn", "crow_wound"), gain=0.4, name="Tuk wound thanks")

    # --- S17 title bells close the count
    mix.lay(chorus([(note(n), 3.5) for n in ("C5", "G5", "E6")], bell, gap=0.35), at=at("title_rise", "title_in"), gain=0.5, name="title bells")
    return mix