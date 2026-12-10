# ASHEN RISE — Story and Cut

The master script bible for the film. `BACKGROUND.md` is the authority for the world,
`CHARACTERS.md` for the cast. This file is the authority for the cut: every shot's length,
set, cues, camera, action ranges (frame numbers inclusive, tiling each shot with no gaps),
sound, transition, colour and continuity. The shot modules in `shots/` implement this file
and never change it; `FRAME_BY_FRAME.md` is generated from the modules (with
`validate_script.py` proving the two agree on numbers, cues and tiling).

**Format.** Wordless animated short, 150.00 s, 3,600 frames at 24 fps, 1920x1080 finished,
rendered 1280x720 and scaled up (kit default). 17 shots, 240 beats of 15 frames (96 bpm);
every cut falls on a beat. No dialogue, no intertitles except the final title: the film is
acted, in the PAO manner, by one Panda rig, animated props, paper figures, light and score.

## Logline

On the last night of the world, a 12-year-old bell-runner who has only ever carried other
people's letters must cross a sea of ash, light a dead tower's lamp, and ring the first
sunrise his town has ever seen — before the Ash Tide buries Emberfall at the twelfth bell.

## Theme (the coming-of-age argument, in one paragraph)

Coming of age is staged as a change of **verb**: deliver → refuse → climb → carry → ring.
Pao begins as the town's legs (he moves its words), discovers the town's decision is
surrender dressed as arithmetic (the vault), and ends as its voice (the handbell), having
carried a light instead of a letter. Two refusals define him: he will not burn his
grandmother's scarf to light the lamp the easy way (S07 — inheritance is carried, not
fuel), and he will not walk away from the town that let him down (S13's lanterns are lit
for the vault-sleepers too, last and without spite). The world still ends — the square is
buried in S12 and stays buried — so the film's claim is precise: growing up is not saving
the place; it is being the first person willing to carry light out of it.

## Structure (five acts, seventeen shots)

| Act | Shots | Frames | Time | Names |
|---|---|---|---|---|
| I. The Last Dawn | S01–S04 | 840 | 0.0–35.0 s | bell_rope_wake, market_run, tide_wall, vault_refusal |
| II. The Ash Sea | S05–S06 | 480 | 35.0–55.0 s | sled_slope, bridge_crawl |
| III. Fire and Climb | S07–S11 | 1,140 | 55.0–102.5 s | furnace_choice, tower_climb, gale_ascent, crow_key, gate_crank |
| IV. The Tide and the Lights | S12–S13 | 420 | 102.5–120.0 s | tide_hits_town, light_convoy |
| V. First Sunrise | S14–S17 | 720 | 120.0–150.0 s | mirror_open, first_sunrise, handbell_dawn, title_rise |

Total 3,600 frames = 150.00 s. SECONDS in film.py is 150.

## Colour rules (enforced by review; numbers in world.py)

- Palette: `world.py` (ASH warm grey, BONE, RUST, EMBER, BELLGOLD, SCARF_RED, GATE_CYAN,
  FIRST_SUN). The world is ash and rust; each saturated colour means one thing.
- No warm gold light before S07's first flame (f150 of furnace_choice). The scarf red is
  the single saturated exception early, because it is worn cloth, not light.
- GATE_CYAN marks only the Sky Gate's working machines (beacon lamp, crank hub ring).
- GREEN appears exactly once, at S14 f168 (grass catching the beam). No green tag anywhere
  earlier; validate_script bars a green ACTION range outside S14–S17.
- FIRST_SUN gold belongs to the real sun disc and its panel light from S15 on; the mirror
  beam (S14) is white-gold, sun is warm gold — the film teaches the difference by shot.

## Motifs (planted and paid off)

| Motif | Planted | Paid off |
|---|---|---|
| Red scarf | S01 (blanket on cot) | S07 refused as fuel; S15 held in first light; S16 re-knotted as badge |
| Letter tube / letters | S02 (rounds), S04 (Long Sleep letter) | S04 set down; tube empty by S07; handbell replaces it S16 |
| Tide-table paper | S01 (nailed by cot), S03 (copy in paw) | S03 second reading = decision to run |
| Tuk's key | S01 (back, spinning down), S09 (blown, kept) | S10 given to crank; S16 returned by winding |
| Lanterns | S05 dressing (unlit, slope posts) | S13 chain lit; S16 valley answers flashes |
| The broom standard | S02 (ash-sweeping, rack) | S13 carried upright in convoy |

## Sound (score.py / sounds.py; laid on shot CUES with film.at)

Wordless, by code (kit.sound): a low pad bed (A2–E3–C#4 roots), Pao's three-note figure
(D5–A5–F#5, delivery chime → handbell), Grandma's low bell (one toll under S03, S11),
Tuk's tick (rate follows his key), wind hiss (band noise, swells at S03/S09 cues), sled
scrape (band hiss + slide), plank snap (pluck burst), furnace breath/roar (low noise),
crank creak (slide pairs), tide rumble (sub thud + grain hiss, cut to near-silence S12),
lantern clicks (tiny bells), twelfth bell + title bells (S15 cue, S17). Master: -14 LUFS
target by kit measurement; fade_out 0.5 s. Every cue in the table below is a score anchor:
if a cue moves, the shot's CUES and this file move together.

## The cut — shot by shot

Frame ranges are inclusive and tile each shot (f0 to FRAMES-1). Cue times are seconds at
24 fps, written as round(frame/24, 2). Camera entries name the move; exact positions live
in each shot module. "Set" names sets/<name>.py. Transitions are in film.py TRANSITIONS.

### S01 bell_rope_wake — 240 f (10.00 s) — loft — Act I
Pao asleep in the Bell Tower loft. The dawn bell rope drops beside his cot; tangled, he
must ring the town awake by hand, grab his bag, and run — his last ordinary morning.
- f0–f47: Bell tolls once (cue bell_rope, f0/0.00). Rope end swings down beside the cot.
  Pao sits bolt upright (sleep blend → startle, cue startle f24/1.00), ears up, scarf
  blanket sliding off. Camera: locked medium, cot left, rope centre, tide-table right.
- f48–f119: The rope loop catches his ear (tangle_hop, f72/3.00). He hop-spins across the
  loft, chair decoy rocks, lands sitting hard and untangles by going still — first joke,
  first stillness. Camera eases right with him, never cutting.
- f120–f191: He plants both feet and pulls the rope hand over hand (rope_pull, f120/5.00);
  the bell above answers (light swing in loft, score toll), dust shakes from beams,
  scarf falls from the peg and he catches it one-pawed without looking up.
- f192–f239: Satchel grab (bag_grab, f192/8.00; tube to back), one head-turn reading the
  tide-table's red X, exit right past camera (loft_exit, f216/9.00); empty loft holds the
  last 12 frames, chair still rocking a quarter-turn. Transition in: none (hard open on
  the bell, like PAO). Out: dissolve 0.50 s to S02 (same heading right, run continues).
- Sound: bell toll, rope creak (slide), soft flops (thud), scarf catch (tiny bell),
  chair tick. Colour: ash grey loft, one red scarf, cold window light.

### S02 market_run — 240 f (10.00 s) — street — Act I
Dawn rounds at a run: awnings, crates, a queue of paper backs at the letter-rack, and the
town's first wrong note — no stove smoke anywhere.
- f0–f59: Sprint between stalls (run_start, f0/0.00), waddle lively 1.6, tube bouncing.
  Tuk launches from the rack in a corrected arc (crow_blown prop arc, tick). Camera tracks
  laterally right, awning canvas flapping at frame edges (tick rotation on kept canvas).
- f60–f119: Crate stack hit at f60 (crate_hit, f60/2.50): he belly-catches the top crate,
  sets it down spinning (crate prop rotates in tick), first letter slips from the tube.
- f120–f179: Awning-pole dodge: full spin (pose twist) under low canvas (awning_dodge,
  f120/5.00); he catches the slipped letter mid-spin in palm_r (letter_catch, f156/6.50).
  Tuk swoops the correction past his ear, missing by design.
- f180–f239: Vault-door skid stop (vault_arrive, f180/7.50): dust settle, coat-pats,
  breath, look up at the wheel. Cold stoves in dressing: iced kettle props, no smoke motes.
  Out: dissolve 0.50 s to S03 (rise to ridge). Sound: steps panning, crate thuds, canvas
  flap (hiss band), letter tick, arriving skid (slide).

### S03 tide_wall — 150 f (6.25 s) — ridge — Act I
The film's first wide. From Grandma's overlook: the ash sea, and on it, moving, the Tide.
- f0–f74: Locked extreme wide: Pao small on the crest (overlook_arrive, f0/0.00), flats to
  horizon, Tide wall a slow toppling line at the far foot. He shades his eyes (arm raise).
- f75–f113: Push-in (camera dolly by look-at lerp): surge speeds (tide_surge, f75/3.12;
  bank prop translate accelerates in tick), scarf lifts horizontal (gust pose, scarf_lift
  f90/3.75), Grandma's low bell tolls once under (score). He lowers his arm very slowly.
- f114–f149: One look down at the tide-table copy in his paw, then the turn (turn_run,
  f114/4.75): heading flips, he runs down-frame toward town; camera holds empty ridge and
  Tide for the remaining beat. Out: dip 0.75 s to S04 (act-internal nightfall of hope).

### S04 vault_refusal — 210 f (8.75 s) — street (vault door dressed) — Act I
The Council's answer, behind steel. Pao offers the Long Sleep letter; the town's rulers
decline, kindly, by dimming. He sets the letter down and walks away from the only warm room.
- f0–f47: Wheel turns (wheel_turns, f0/0.00; kept wheel rotates in tick), light slit
  widens. Pao presents the letter with both paws at porthole height (letter_presented,
  f48/2.00 ends the range as both paws reach full extension).
- f48–f95: Paper council faces lit inside the porthole (faces_dim range start); one hand
  silhouette rises (kept shape translate in tick) — and stops, hovering, undecided.
- f96–f143: Faces dim one by one (stepped glows in tick; faces_dim cue f96/4.00). Pao's
  letter lowers to his waist; ears droop (pose ears + head_nod). No slam — a sigh (score).
- f144–f209: He lays the letter on the step, pats it once (letter_set_down, f144/6.00),
  steps back two paces (step_back, f168/7.00; backward waddle path, heading held), one
  head-shake, then turns to the ridge heading. Last beat holds the empty step and letter.
  Out: dip 0.75 s to S05 (night, slope). Sound: wheel creak, bell-phone muffle (low pad
  through room()), letter paper (hiss short), step-back scuffs.

### S05 sled_slope — 240 f (10.00 s) — slope — Act II
Mara's sled, borrowed at speed. The film's first joy since the wake, and the first time
Pao travels faster than his own worry.
- f0–f23: Crest stance: Skip underfoot (sled prop, ground), tiller in paw, Tuk tucked in
  the tube with head out. Crouch ready. Unlit lantern posts pass in dressing (S13 plants).
- f24–f71: Launch (launch, f24/1.00): sled and Pao slide the slope line together (shared
  path function of t in act/tick), ash spray burst trails, scarf streams behind.
- f72–f143: Carve S (carve_one, f72/3.00): two heading swings, weight-shift twist/rock,
  lantern posts whip past. Camera: side tracking pan, lens 35, slight handheld shake
  (fx.shake by t) only here and S09 — speed has a texture.
- f144–f203: Rock near-miss (rock_near_miss, f144/6.00): deep crouch + twist left, sled
  on edge (tick roll), both paws windmill one beat, recovery. Tuk's head pops higher.
- f204–f239: Brake (brake, f204/8.50): feet drag, spray fan, full stop at the bridge foot;
  he stands, shakes ash from ears, faces the bridge. Out: dissolve 0.50 s to S06 (same
  ground, camera settles). Sound: sled scrape crescendo, wind up, rock tick, brake fan.

### S06 bridge_crawl — 240 f (10.00 s) — slope — Act II
Fourteen metres of planks over the reservoir crack, crossed the way Mara's rule demands:
on hands and knees, after the snap teaches why.
- f0–f71: Side-on wide: first steps onto the bridge (bridge_step, f0/0.00), each plank
  flex tested (kept plank rotations in tick, tiny), rope rails sway. Crack depth below.
- f72–f119: Plank snap (plank_snap, f72/3.00): right-foot plank breaks (kept plank drops
  in tick, splinter burst), stagger, windmill, knee down on sound planks. Tuk lands on
  the rope rail as anchor, wings out.
- f120–f191: Belly crawl (crawl_start, f120/5.00): low crouch pose, alternating reach
  (mf.reach by t), inching across; scarf drags on planks; camera tracks alongside, low.
- f192–f239: Far side (far_side, f192/8.00): stands, stamps the test plank twice in
  disbelief-joy, one look back across the crack at the buried-side town lights, picks up
  Skip by the tiller. Out: dip 0.75 s to S07 (furnace dark → flame). Sound: rope creak,
  snap burst, knee thump, crawl scuffs, stamp x2.

### S07 furnace_choice — 300 f (12.50 s) — heartfire — Act III
The film's still centre. In the Sky Gate's furnace room, Pao lights the pilot lamp —
and refuses the easy fuel. Grandma's way was scarf-as-insulation, tended by hand; the
shot holds until he finds his own way: the scarf stays on his neck, and his paw stays
on the lamp until the third breath catches.
- f0–f35: Cold room, frost on lamp glass. He kneels (crouch build), scrapes frost clear
  with a paw edge. Breath fog motes. Cold cyan lamp ring off (GATE_CYAN unlit until f198).
- f36–f95: Flue opens (flue_open, f36/1.50; crank prop tick), good-wood armful placed
  (kept sticks, held then grounded), tinder laid with both-paw care. Kettle prop on side
  shelf (steam cue planted, unfired — the cold world).
- f96–f149: The scarf decision (scarf_unwrap, f96/4.00): unwraps it, holds it over the
  flue collar in Grandma's shape; the pose holds a full beat too long; he lowers it,
  pats it flat, re-knots it at his own neck (bow + arm across). No flame yet — warmth
  is the film's first gold, and it is withheld until he has chosen.
- f150–f197: First flame (first_flame, f150/6.25): tinder catches small, leaning towards
  his staying paw (flicker glow in tick); his face is lit warm for the first time in the
  film. He does not flinch or grin; he breathes slower (breath pose rate halves).
- f198–f299: Third-breath catch (third_breath_catch, f198/8.25): lamp steadies (cyan ring
  answers faintly with the flame — the machines agree), Tuk settles on the flue pipe.
  He stands slowly (lamp_steady, f240/10.00), takes Skip, looks up the stair shaft light,
  and exits up. Out: dissolve 0.50 s to S08 (upward continue). Sound: scrape, wood knocks,
  cloth, match-less catch (hiss bloom), kettle tick, first soft roar (low noise) — then,
  deliberately, quiet room tone under the climb.

### S08 tower_climb — 180 f (7.50 s) — loft (stair dressing) — Act III
Inside the gate tower: the stair Grandma climbed ten thousand times, now Pao's to climb
once, properly.
- f0–f71: Stair enter (stair_enter, f0/0.00): waddle up the step path (3D at-line in loft
  set dressed with stair blocks, rail, grate above), sled left below (dressing note).
- f72–f119: Landing pause (landing_pause, f72/3.00): sits on the step (sitting blend),
  drinks from flask (held prop to lips socket), breath rate settles; Tuk corkscrews down
  past camera to land beside him (tick arc).
- f120–f179: Grate gust (gust_at_grate, f120/5.00): hatch grille flaps (kept flap tick),
  ash sifts down (hang motes), he tucks the scarf in (arm across) and resumes faster
  (climb_resume, f144/6.00), exiting top-frame. Out: dissolve 0.33 s to S09 (outside).

### S09 gale_ascent — 240 f (10.00 s) — gate — Act III
The outside ladder, in the Tide's breath. The film's weather worst-case, played as
climbing technique: lean, grip, ignore.
- f0–f23: Deck edge, wind rising: he grabs the mast ladder (ladder_grab, f24/1.00 ends
  the range with both paws on rungs), scarf snaps horizontal for the first time.
- f24–f95: Climb in gale: lean-in pose (twist + hold), slow alternating steps, ash
  curtains streak sideways (burst motes translated by tick), deck lamps gutter.
- f96–f159: Peak (gale_peak, f96/4.00): gust pins him flat to the ladder, one paw slips
  and re-grabs (arm bump), Tuk blown in a full loop (crow_blown, f132/5.50), lands on
  Pao's head once, shakes off, rides the rail down. Camera shakes with him (fx.shake).
- f160–f239: Crest (deck_reach, f192/8.00): onto the deck, knees down, breath; wind
  drops one notch in pose and score; he looks at the seized crank hub, then at Tuk.
  Out: dissolve 0.33 s to S10 (same deck, closer).

### S10 crow_key — 180 f (7.50 s) — gate — Act III
The film's bargain, given to a toy so the machines stay honest: the key that fits the
crank is the key in Tuk's back. He gives it. Flight is the price.
- f0–f47: Deck face-off: Tuk hops onto the hub (kept crow prop arc in tick), key spinning
  down (tick rotation decay). Pao kneels to crow height — the film's only eye-level
  human-toy framing, held tender.
- f48–f95: The offer (key_offer, f48/2.00): Tuk bows (pitch drop), key separates to the
  hub face (kept key shape placed in tick), Pao reaches two-pawed (mf.reach) and takes it.
- f96–f143: Key turns (key_turns, f96/4.00): half-turn with a groan (hub rotation tick,
  rust burst), Tuk's wing plates droop (tick rotate), spring_gives at f120/5.00 as his
  tail flight-pose folds; he hops down and sits, smaller.
- f144–f179: Seated (crank_seated, f144/6.00): key full home, pat for the crow, both look
  valley-ward: the Tide's far edge creeps in the wide background. Pao grips the crank,
  plants his feet. Out: cut to S11 on the grip (action cut, crisp — PAO manner).

### S11 gate_crank — 240 f (10.00 s) — gate — Act III
Two heaves, one quarter-turn. The heroism is mechanical and total: a child becomes a
counterweight, and stays one until the tower agrees.
- f0–f35: Stance set: feet wide, scarf tucked, Tuk shoulder-mounted (held prop). Lean builds.
- f36–f95: Heave one (heave_one, f36/1.50): whole-body push, heading swings 0→35°, crank
  rotates in tick, rust dust burst at hub, cables creak.
- f96–f149: Heave two (heave_two, f96/4.00): recovery step, second push, heading →70°,
  cables tauten (kept cables scale/place tick), crown silhouette above shifts one notch.
- f150–f239: Quarter-turn completes (quarter_turn, f192/8.00 at full release): he rises
  from the push into a skyward look (head_nod up), the crown beacon answers with one
  small cyan flash (tick glow), Tuk rattles wing-burst applause from the shoulder.
  Grandma's bell tolls once under (score). Out: dip 0.75 s to S12 (the consequence: town).

### S12 tide_hits_town — 180 f (7.50 s) — ridge (town wide) — Act IV
The one compass break: the Tide comes toward camera, into Emberfall, while Pao is unseen
far away doing the crank. The film does not cheat the burial.
- f0–f47: Extreme wide valley: lit window squares, bell tower centre (tide_crosses_rim,
  f48/2.00 cue at rim crossing ends range). Tide wall topples over the far rim toward us.
- f48–f101: Burial order (windows_dark, f84/3.50): windows go dark one by one (kept glow
  materials stepped in tick) as the ash foot reaches each street; tower window last.
- f102–f179: Square buried (square_buried, f132/5.50): slow topple fills frame bottom,
  ash motes thicken, tower top remains an island. One town-bell toll under ash, then a
  four-beat near-silence gap held into the cut. Out: dissolve 0.50 s to S13 (lights).

### S13 light_convoy — 240 f (10.00 s) — slope — Act IV
The answer to S12, in the same white: one lantern, then a chain, then a town walking
out under lights a child strung on his way up.
- f0–f23: Empty grey slope, unlit lantern posts (planted S05). First lantern sparks
  (lantern_one, f24/1.00): tick flicker building to a steady glow, dust halo.
- f24–f119: Chain (lanterns_chain, f72/3.00): each post lights in sequence down-slope
  (kept lantern glows stepped by t), nearest largest, farthest pinpricks — a sentence
  of light being written across the flats.
- f120–f203: Sledges move (sledges_move, f120/5.00): paper-figure sledges translate along
  the slope line in tick (hand-sledges, broom-bearer upright at centre), following the
  lanterns without hurry. No faces; lanterns are the faces.
- f204–f239: Last lantern (vault_lantern_last, f180/7.50): a grey vault lantern lights at
  the trailing edge — the Council's, lit by other hands, lit all the same — and the
  convoy goes on off-frame. Hold the lit path. Out: dip 0.75 s to S14 (wonder after grief).

### S14 mirror_open — 240 f (10.00 s) — gate — Act V
The crown opens like a flower that has waited twelve years to be asked properly.
- f0–f47: Closed bud silhouette against ash sky, beacon pulse (tick glow), Pao small at
  the crank below, Tuk a shoulder knob. Wide, still.
- f48–f119: Petals unfold (petal_one, f48/2.00): kept mirror panels rotate open in tick
  sequence, one beat each; motes in the opening wedge brighten as the sky admits light.
- f120–f167: Beam strike (beam_strike, f120/5.00): shaft light intensifies (kept shaft +
  glow ramp in tick), sun disc edge appears behind crown, Pao shields then lowers his
  eyes-paw (awe face), Tuk shades with a wing plate.
- f168–f239: Green catch (green_catch, f168/7.00): far-ridge grass patch swaps grey→green
  in tick material, the only green in the film; crown_open at f204/8.50 fully flowered.
  Wide hold as white-gold wins the frame. Out: dissolve 0.50 s to S15.

### S15 first_sunrise — 180 f (7.50 s) — ridge — Act V
Bell twelve, answered by weather: the ash ceiling burns clear from the east and the sun
comes up over a buried town and a walking one.
- f0–f35: Pre-dawn crest wide: Pao + shoulder-Tuk silhouettes, beam column distant over
  the town island-tower (S12 geography paid off at distance).
- f36–f101: Sun edge (sun_edge, f36/1.50): sun disc prop rises behind the ridge line
  (tick translate), panel light warms (kept panel energy ramp), ash band clears
  (horizon glow band prop ramp). Scarf red against gold begins here.
- f102–f179: Ash ceiling burns (ash_ceiling_burns, f84/3.50), twelfth_bell at f120/5.00
  (score bell, unseen tower), then warmth (f150/6.25): Pao unties the scarf and holds
  it out flat in direct light — held f150–179, breath settling. Cut on the held colour.

### S16 handbell_dawn — 180 f (7.50 s) — ridge — Act V
The other verb, learned: Pao rings. Close, warm, and — for four beats — funny again
(Tuk's thanks-winding), because the film trusts its ending enough to smile.
- f0–f35: Close crest three-quarter: handbell lifted from his belt (bell_lift, f36/1.50),
  scarf re-knotted as keeper's badge, Tuk shoulder-mount looking down-valley (look_at).
- f36–f71: First ring (first_ring, f72/3.00): swing arc (arm pose build), bell prop swings
  with wrist in tick; below, town figures begin up the path (far silhouettes translate).
- f72–f119: Three ringing swings building (pose bumps), valley answers: scattered lantern
  flashes far below (kept distant glows tick), kettle steam somewhere (motes thread).
- f120–f179: Town crests the ridge base (town_answers, f120/5.00 continues): figures enter
  bottom frame as silhouettes; coda (crow_wound, f156/6.50): Pao winds Tuk once from the
  bell handle, Tuk tail-up rattle; both look at the sun; final grown stillness to cut.

### S17 title_rise — 120 f (5.00 s) — gate — Act V (title shot)
- f0–f119: Slow push wide: open mirror crown over the valley, sun high and warm, convoy
  lights still visible as a dotted path (kept glows). Title ASHEN RISE fades in at
  f24 (title_in, f24/1.00) in the left sky, holds to f119; film fades out last 0.50 s.
  TITLES in film.py. Out: end.

## Transitions (film.py TRANSITIONS; durations split over the cut, kit manner)

Dissolves 0.50 s: S01→S02, S02→S03, S05→S06, S07→S08, S12→S13, S14→S15.
Dissolves 0.33 s: S08→S09, S09→S10.
Action cut: S10→S11 (grip → heave, crisp).
Dips (night/time): S03→S04 0.75 s, S04→S05 0.75 s, S06→S07 0.75 s, S11→S12 0.75 s,
S13→S14 0.75 s. Hard open (no in-transition, FADES in = 0.0); fade out 0.50 s at S17 end.
S15→S16 and S16→S17 are hard cuts on colour/action (held scarf → lifted bell; stillness →
title push) — listed in film.py as no-transition pairs, deliberate.

## Sets, props, moves (implementation map)

- Sets: loft (S01, S08 dressed), street (S02, S04 vault-dressed), ridge (S03, S12 town-wide
  dressing, S15, S16), slope (S05, S06 bridge-built, S13), heartfire (S07), gate
  (S09–S11, S14, S17). Each set's .py brings its .sculta and light; shots add tick motion.
- Props (props/*.sculta + kept shapes in dress): sled (Skip), crow (Tuk, key separate),
  handbell, lanterns, vault wheel/door dressing, bridge planks, mirror panels, sun disc.
- Moves: film/ashen/moves.py (adapted from the kit's PAO feature moves: alive, walk,
  face, look_at, hop; all functions of t, no frame state — see film/README.md, Shot).
- Pictures: code-drawn paper faces/pictures via stage.picture (vault faces S04, keeper
  wall picture S01) — drawn shapes, no generated imagery. Recorded in REVIEW.md.

## Continuity ledger (things that must not drift)

- Scarf: red (SCARF_RED) everywhere; Mara's tiller scarf blue-grey, never red.
- Key: in Tuk's back S01–S10 f47; hub S10 f96–S11; returned S16 f156 coda.
- Lanterns: unlit posts S05–S06; lit chain S13 only; handbell answers S16.
- Sun: pale disc only, never direct, until S15 f36; beam precedes sun (S14).
- Green: only S14 f168 grass swap (and its S15–S17 continuation in shot).
- Letter: presented S04 f48, on step at S04 end; never seen again (town walks out
  past it — S13's trailing vault lantern passes frame edge, letter forgotten
  correctly).
- Bells count: score tolls 1 (S01), 2–4 (S02–S04 underscoring), 5–8 (S05–S07 thinning),
  9–11 (S08–S11), 12 at S15 f120, handbell answers S16. A bell heard is a bell counted
  in score.py comments.
- Heading geography: out-and-up (+y, away) throughout; S12 alone reverses (Tide toward
  camera). No shot may mirror Pao's travel direction except S03's turn_run and S04's
  step_back, both story-marked reversals.

## Render & review obligations

make.py ashen list/check/sound must pass locally (Python 3.13 + bpy) and on GitHub;
stills/sheets per shot are Muse-reviewed (REVIEW.md) before the rough cut is accepted;
the rough cut (1-in-3, 640x360) is the local "full movie" deliverable unless a final
pass completes. Final: GitHub "Make the movie" real (env FILM=ashen) or
`python film/make.py ashen all` (~3,600 frames; budget honestly in HANDOFF.md).
Nothing in this file may promise a render the kit has not survived: stills first,
sheet second, rough third, final last — in that order, every time.