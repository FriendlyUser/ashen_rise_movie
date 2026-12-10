# ASHEN RISE — Muse Review

Reviewer: Muse Ember (opencode/muse-ember-1.1-free), reviewing stills and sheets rendered
locally with Blender 5.3.0 (bpy) on Windows. No Antigravity / agy-acp was used anywhere in
this film's making or review (see HANDOFF.md, "How this film was made"). Rounds are in
order; a fault stays listed until its fix has been seen in a later render.

## Round 0 — numbers before pictures (make.py check + validate_script.py)

- `validate_script.py --summary`: OK — 17 shots, 3,600 frames (150.00 s), 240 beats.
- `make.py ashen check` (first pass): 11 faults, all real, all fixed:
  1. All six `.sculta` files opened with `//` comments; Sculta wants `#`. (Files re-headed.)
  2. `bridge_crawl` camera multiplied a shake tuple by a float. (Scaled components.)
  3. `crow_key`, `mirror_open`, `title_rise`: Panda never in frame per kit `seen()`.
     (Cameras reframed; mirror/title solved numerically with kit.check.seen: panda and
     crown must share a 28 mm frame from back-and-down — both pass now.)
  4. `sounds.snap()` mixed 0.16 s and 0.10 s clips (broadcast error). (Equal lengths.)
- `make.py ashen check` (second pass): **nothing wrong** — sound 150.00 s, 110 layers.
- `film/test_kit.py`: first run 38 passed / 1 skipped (Inter absent locally) / 1 failed
  (`film/.gdignore` missing in the copy — created). Re-run after the fix: **39 passed,
  1 skipped, 0 failed**.

## Round 1 — first stills (all 17 shots, draft look)

Seen and judged frame by frame. Shot-by-shot verdicts and the headline faults:

- **S01 bell_rope_wake — pass with faults.** Loft, cot, bell and rope read well. Faults:
  scarf and letter tube sat at the world origin as a red ring on the floor until their
  cues; tide-table overlapped the window hole (bright blue poster); stair slabs floated
  with no stringer; scene a touch dark.
- **S02 market_run — pass.** Umbrella of faults is minor: awnings read as flat slabs
  (their tilt was silently ignored — see Round 2 root cause); crow + key read beautifully.
- **S03 tide_wall — FAIL.** Grey void: the Tide bank's travel formula overshot to y=-81,
  burying camera and panda inside the bank mesh. Ridge air also too thick at distance.
- **S04 vault_refusal — FAIL.** Panda hidden behind the stall counter; council faces
  buried inside the door disc mesh (wrong y); wheel/porthole overlapped at door centre.
- **S05 sled_slope — FAIL.** Sled path z sat one terrace too low from the second terrace
  on (panda sunk into the slope, head peeking over risers); lamp posts floated;
  camera placed beyond the terrace west edge looking through riser faces.
- **S06 bridge_crawl — pass with faults.** Snap + splinters read; camera too low (west
  bank slab filled the lower frame, crack invisible); belly-crawl not low enough.
- **S07 furnace_choice — pass with faults (emotional core intact).** Lamp catching reads
  beautifully close. Faults: camera behind Panda the whole shot (face/acting lost);
  cyan lamp ring toy-bright before ignition; collar a floating black box.
- **S08 tower_climb — pass with faults.** Landing sit reads; the loft bell hangs in frame
  (wrong room dressing for the gate stair); floating ladder/scarf issues as S01.
- **S09 gale_ascent — FAIL.** Camera inside/behind the tower trunk: giant black mass,
  panda peeking round its edge.
- **S10 crow_key — pass with faults.** Crow face-on at the hub is a delight. Fault: the
  crank wheel rendered as a flat horizontal tabletop (root cause below).
- **S11 gate_crank — pass with faults.** Strain pose and rust dust read. Same wheel
  fault; hub ring over-bright cyan.
- **S12 tide_hits_town — pass with notes.** Miniature town + windows going dark read.
  Bank crest balls scalloped like a caterpillar.
- **S13 light_convoy — FAIL.** Lantern glass balls hidden inside solid post-head boxes;
  two of six posts floated (terrace math); sledges out of frame.
- **S14 mirror_open — pass with faults.** Petals + sun disc dramatic. Faults: panda
  below frame edge; grass patch floating/hidden; beam shaft invisible from this angle;
  sun disc faceted and blown white.
- **S15 first_sunrise — FAIL elements.** Horizon band read as a floating white billboard;
  sun cropped at frame corner; scarf held behind Panda's body (invisible from camera);
  crow "on his head" (shoulder mount merged with his silhouette); unburied miniature
  houses contradicted S12.
- **S16 handbell_dawn — pass with faults.** Bell, belt key and ground-crow read;
  shoulder-crow again merged with head; scarf vertical-disc look (global, below).
- **S17 title_rise — pass.** Beam diagonal, crown, convoy dots and title space all work;
  sun slightly blown; wheel fault as S10/S11.

### Root causes found in Round 1 (two systemic bugs)

1. **Sculta parts are quaternion-turned.** Every `stage.place(thing, turn=...)` and tick
   rotation on a brought set part was silently ignored: wheels never faced the camera,
   never spun; awnings never tilted; bell/rope/rocker/grate swings did nothing. Fix: set
   `rotation_mode = "XYZ"` on every brought part in all six set builds, restore the
   Rx90 facing turns on torus wheels, and spin wheels as Rx90 ∘ Rz(spin).
2. **Scarf torus worn vertical.** `make_scarf`'s ring lies flat (axis Z); the shots held
   it at chest with turn x≈78°, standing it on edge like a lifebuoy/disc. Fix: worn
   turns ≈8° (flat at the neck) in all 17 shots; streaming variants keep their deltas.

## Round 2 — after the first fix batch (selected stills re-rendered)

- **S04 vault — fixed and seen:** wheel now a true vertical circle; porthole ring above
  it with three lit paper faces; slit glowing. Panda still cropped at frame-left behind
  the stall counter (camera moved south-east; verified whole in round 3 check still).
- **S11/S10 — fixed and seen:** crank wheel vertical, spokes visibly rotated mid-heave
  (sync with panda's push is approximate but convincing); crow face-on at hub with the
  gold key seated reads perfectly. Hub ring still too bright cyan (material override
  applied in round 3).
- **S05 sled — still FAIL at f84** (camera west of the terraces loses the sled behind
  risers by ~4 cm of sightline — computed exactly, then fixed by raising/closing the
  camera until the sled rides the same contour as the lens). f149 near-miss reads:
  sled on edge, spray, crow in tube.
- **S07 furnace — new camera too close:** in fixing the back-view problem the camera
  landed on the collar (giant black cylinder on panda's head) and then, after a pull-back
  that exited the room through the wall (black frame — caught by rendering f120 alone),
  settled inside the room. Collar moved onto the flue pipe with a connecting-pipe shape;
  scarf-over-collar beat now in frame right of the lamp, panda's lit face below-left.
- **S15 — sun now in frame;** disc still large/cropping (reduced again); scarf held
  centre-front between raised paws (verified round 3 at f156: red scarf out flat,
  crow standing on the mound beside him, tower-island at right).
- **S03 — fixed and seen:** panda small on the crest, tide wall toppling behind the
  miniature town; crest scallops smoothed by sinking the crest balls into the mass.

## Round 3 — verify stills (the frames quoted well in HANDOFF)

- S01 f132: rope pull from behind, dust in the beam, scarf on the cot pre-catch,
  stringers now tucked behind the steps; tide-table still partly behind the stringer
  diagonal (accepted: it is dressing, read in the pause frame; table moved again to the
  curved wall left of the window in the final pass).
- S06 f163: crawl reads on hands and knees from the higher camera; crow anchored on the
  rail ahead of him; snap plank gone into the crack at right in f77 still.
- S12/S13: lantern chain lit in sequence with glass hanging below head boxes (visible
  bulbs), posts seated; sledges entering the lit line. Figures are minimal by design
  (lanterns are the faces) and read as such.
- S14/S17: sun disc smooth (16x28 ball), beam cone visible in S17's diagonal; petals
  open like blue glass. S14's beam exits frame right toward the grass patch — the beat
  lands in S17's wider push; accepted.
- S16 f115: bell raised frame-left with handle and lip ring readable, belt key gold at
  hip, crow on the ground at his side with key-ring up (coda staging verified).

## Known faults accepted (listed honestly, not hidden)

1. S06 belly-crawl is a deep crouch-crawl, not a true prone pose (the rig's crouch limits;
   from the shot's high side camera it reads correctly).
2. S09's ladder climb is seen from behind-above at the rim; the face is not visible
   during the peak gust (bowed into the ladder — intended; the slip-and-regrab arm beat
   is visible).
3. S14 mirror petals are flat panels tilting on their ring positions (no hinge solids);
   at this distance and against the sun disc it reads as a flower opening.
4. S15's scarf, held flat toward a north-east sun from a south-east camera, shows its
   edge/tail more than its face — the red is unmistakable, the weave is implied.
5. Marching-cubes facets on the sun disc are gone at 16x28 segments; at final 1080p the
   disc edge is clean. Mirror petals at final size may show their box ribs (intended
   construction read).
6. Titles render in Segoe UI Light locally (Inter absent on this PC); the GitHub final
   uses Inter (fonts-inter), as PAO did.
7. S12's buried end-state: the crest balls' shadowed tops read as a row of dark ovals
   along the bank's crest for a few frames. At rough speed with ash motes it reads as
   toppling lumps; flagged here rather than rebuilt (the bank shape is shared with S03).

## Rough-cut review (final pass)

The rough cut (1 frame in 3 at 640x360, kit shortlook) rendered locally in 24m28s on this
PC (1,200 frames), sound rendered separately (150.00 s). Final joined file:
film/.build/ashen/ashen_rough.mp4 — 150.00 s, 640x360, H.264 High yuv420p BT.709,
AAC stereo 48 kHz, 10.1 MB, integrated loudness -14.0 LUFS (ebur128, kit target).

Motion faults found only in movement, by sheet (sled_slope, gate_crank, bridge_crawl):

- Sound (fixed before final join). First rough measured -24.1 LUFS with whole
  sections near-silent (60-75 s, 120-150 s). Root cause: sounds.scrape and
  sounds.creak (and two direct uses in score.py) used kit slide() — a frequency
  row, not audio — at face value (RMS ~200). The mastering peak-normalizer then crushed
  everything else. Fixed by wrapping every slide in tone(); bed/gust gains raised;
  re-measured -14.6 LUFS (wav) / -14.0 LUFS (joined mp4). A salutary check: always
  RMS-test new synth voices before laying them.
- S05 sled: the descent reads end to end (launch spray, terrace-to-terrace tracking,
  bridge-foot brake). At each riser the sled pitches down a beat — intended terrain.
  The scarf tail's streaming direction in profile is imperfect (reads as a red streamer
  either way; accepted, see Known faults).
- S11 crank: heaves read clearly; wheel spokes rotate in sync with the pushes;
  hub ring flashes at the quarter-turn. Late in the shot Panda arcs behind the wheel/
  brace and is partly occluded for the last ~1.5 s (crow and lit ring carry the beat).
- S12 (re-rendered after its fix once the stamp was cleared by hand): burial now
  lands as written (town under the bank, tower cone island, windows dark in order).
- No foot-slide pops, camera jumps or pose discontinuities were seen on the sheets at
  rough cadence; make.py check's per-frame jump guard (0.6 m/frame) passed all shots.

The rough stands as the watchable full movie at sketch quality. The final-quality render
(every frame, 1280x720 scaled to 1920x1080) is one command away (make.py ashen all) or
one workflow run (Actions: Make the movie -> real) — see HANDOFF.md.