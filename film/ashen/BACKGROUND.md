# ASHEN RISE — Background Bible

The world of the film. This file is the authority for places, history and rules.
STORY.md (the cut) and CHARACTERS.md (the cast) must not contradict it.
Canon numbers live in world.py; if a number changes there, it changes here too.
One number may mean one thing: see "Colour rules" in STORY.md.

How to read the film's length. The finished film is 150.00 s at 24 fps: 3,600 frames,
17 shots (S01–S16 and the title shot), every cut on a 15-frame beat (96 bpm, 240 beats).
FRAME_BY_FRAME.md explains every frame range; validate_script.py proves the numbers.

## 1. The one-sentence world

Twelve years after the sky-fire dimmed the sun behind ash, the last lit town on Earth,
Emberfall, keeps one warm valley alive around a furnace-heart called the Heartfire —
and tonight an Ash Tide, a rolling wall of ash from the dead sea, arrives at the midnight
bells to bury the valley, unless somebody climbs the old Sky Gate tower across the ash sea
and relights its mirror beacon before the Tide lands.

## 2. What ended the world (and what did not)

The world did not end in a day, and the film is not about monsters, war or blame. It ended
the way a fire goes out: gradually, then all at once in one place.

- Year 0 — the Sky-Fire. A chain of high fires and ash blooms (the film never names a
  cause; the adults argue about the cause, which is how the audience learns nobody knows).
  For one summer the sky burned orange at noon. Then the ash settled, and kept settling.
- Years 1–4 — the Dimming. Crops failed in the low countries first, then everywhere.
  The sun became a pale disc behind ash; it has not shone directly since. Rain turned to
  grey drizzle that leaves grit on the tongue. Clean water runs downhill to the ash sea
  and does not come back.
- Years 5–9 — the Leaving. The valley towns emptied towards the high ground and the sealed
  places. Emberfall's people dug in instead: a crater-valley with one road out, a bell tower,
  a furnace, and enough stored wood and coal to wait. Waiting became the town's whole skill.
- Years 10–12 — the Quiet. The last outside messenger stopped coming. The town's children
  (Pao's generation) have never seen the sun. They know it from a picture: a yellow circle
  so bright the crayon broke. This is why the ending is an ending: not rescue from an enemy,
  but the first sunrise in a child's life.
- Tonight — the Ash Tide. Once a generation the dead sea sends back its ash as a
  ground-hugging wall, a slow brown-grey surge taller than a house, driven by the pressure
  change where warm valley air meets the cold ash flats. The last one, twelve years ago,
  killed the orchards. This one is bigger: the flats are deeper now, and the valley vents
  are full. The Bell-Keeper's tide-table says it lands at the midnight bells.
  The town has until the twelfth bell to be somewhere else — or buried politely at home.

Tone rule: the end of the world in this film is weather and waiting, not evil. The Tide
does not hate Emberfall. That is what makes the adults' choice tragic rather than stupid:
they are not cowards, they are tired, and the vault is warm.

## 3. Emberfall — the last lit town

A crater valley, roughly 900 m across, with a rim gap on the north-east where the road left.
Everything the town owns is on one walkable loop around a single market square:

| Place | What it is | Film set |
|---|---|---|
| Bell Tower (loft) | Grandma Wren's tower: sleeping loft at the top, rope down to the square, tide-table nailed by the cot. The dawn bell is rung here, by hand, by the runner on duty. | sets/loft |
| Market square | Canvas awnings, crates, the morning letter-rack. Where the town does its pretending-it-is-normal. | sets/street |
| The Vault door | In the square's east wall: a round steel door with a wheel, a light slit and a voice porthole. Built for the Year-4 leaving; now a warm room where the Council sleeps in shifts and decides by bell-phone. | dressed into sets/street (S04) |
| The letter-rack and dawn rounds | Every dawn the runner carries the night's letters (mostly bad news, ration chits and tide-table copies) to the doors. It is a child's job because the doors are low and the lanes are short. Pao has done it for two years. | action, S02 |
| Heartfire (town) | The town furnace under the square. It went out at dawn today — unlit stoves are the film's first quiet alarm, before anyone says "Tide". Its pilot lamp is the same make as the Sky Gate's. | mentioned; cold in S02 dressing |
| Ridge overlook | On the rim gap: the one place you can see the ash sea and the Tide coming. Grandma's tide-table was proved from here. | sets/ridge |
| The ash sea crossing | North-east out of the rim gap: a sled slope down onto the ash flats, then a plank-and-rope bridge over the reservoir crack (the flats split here every year; the bridge is rebuilt every spring and trusted never). | sets/slope |
| Sky Gate tower | On the far ridge, across the flats: a mirror tower built in the bright years to bounce sunlight to the valley (heat, light, signal). Its furnace room is at the base, its stair climbs the inside, its crank deck and mirror crown are at the top. Unlit for twelve years. If its beacon lamp lights, the mirrors open at dawn and burn the ash ceiling off the valley — the old keepers' "clean light". | sets/heartfire (base), sets/loft dressed as stair (S08), sets/gate (deck and crown) |

Distances the film pretends (canon, world.py): town square to ridge overlook 260 m uphill;
ridge to flats foot 180 m down the sled slope; flats crossing to bridge foot 90 m; bridge span
14 m over the crack; far slope to Sky Gate base 220 m. Nobody walks these in real time —
the film edits them into one night's run (see the ellipse notes in STORY.md). Timings the
film does honour: Pao's waddle speed is the app's own (kit/acting.py), so every metre he
covers on screen takes the time a real waddle takes. The sled and the bridge are where the
film spends its speed.

## 4. The Sky Gate — how the ending works, mechanically

The audience must be able to explain the ending back, wordlessly, in one sentence:
"He lit the lamp, turned the crank, the mirrors opened, and the sun came up."
The machinery is therefore deliberately candle-simple:

1. Pilot lamp (the Heartfire's cousin). A furnace room at the tower base with one lamp and
   a flue. It needs a hot start: somebody's fuel, and a hand that stays until it catches
   (S07). Grandma Wren lit it every dawn of her keeping, with one armful of the good wood
   and, the story's wound, her red scarf packed round the flue collar to stop the draught
   stealing the flame — she never burned it; she tended with it. Pao arrives carrying the
   scarf (it was his doorstop, his blanket, his rope-wrap: a child's multi-tool).
2. The stair and the gale. The stair is inside; the last stretch is an outside ladder and
   deck in whatever weather the Tide is making (S08–S09). The wind is the Tide's breath —
   the closer the wall, the harder the gale.
3. The wind-up key and the crank (S10–S11). The crank that opens the mirror crown is seized
   with twelve years of rust. Its hub takes the town clock's winding key — the key Tuk the
   clockwork crow still carries in his back (he was wound from the tower clock).
   Tuk gives the key. It costs him his flight spring: a clockwork bird that cannot fly
   can still ride, watch and ring. (The film's bargain, and its smallest heartbreak.)
4. The mirror crown (S14). When the crank turns a full quarter, the crown's panels unfold
   like a flower towards the east. They do not make light; they admit it: angled mirrors
   throw the real sun (pale through ash, but real) in a clean white-gold beam onto the
   valley, and the beam path burns the ash ceiling clear over Emberfall first.
   The town sees the beam before it feels the sun (S15).
5. The lights (S13). Between the Tide landing and the mirrors opening, the town walks
   out under Pao's lantern-line: the runners' lanterns he strings on the sled slope and
   bridge (established in S05–S06 dressing, lit in S13). Small people following small
   lights across a white flat is the film's widest, quietest image — and the reason the
   vault behind them can stay shut.

What the Sky Gate is not: a weapon, a rocket, or a god. It cannot stop the Tide. It can
only give the town a morning worth walking out into. The Tide still buries the empty square —
the film shows it landing (S12) and does not undo it. Emberfall-the-place ends;
Emberfall-the-people continue. That distinction is the coming-of-age argument
(see STORY.md, Theme).

## 5. The Ash Tide — rules the film keeps

- It moves like a slow wave in a harbour, not like a monster: toppling, rolling, shedding
  ash curtains at its foot. Speed in the wide shots: roughly a running child's pace at
  distance, faster than a walking adult — S12 is timed so the town's lanterns win by one bell.
- It is loud from far away and silent up close: a house-wall of falling ash makes its own
  weather; inside it, sound dies (the score drops to S09's gale hiss and then, at the town,
  to almost nothing for four beats — the film's held breath before the crank).
- It buries; it does not burn, poison or chase. Ash is also the town's soil, insulation and
  grief: the orchard rows under the last Tide are compost now. Children play on it.
- Colour law (see STORY.md): before the lantern lights (S07), the film contains no warm
  gold except the Heartfire pilot lamp's first flame; the scarf red is the one saturated
  colour allowed early, because it is worn, not lit. Green appears only at S14 (mirror beam
  catches the grass on the far ridge — the first green in twelve years, one small patch,
  earned).

## 6. Daily life in the Quiet (texture the shots may dress with)

- Bells are the clock, the law and the post. Dawn bell, work bell, tide-table bell
  (one toll = look east), vault bell (two tolls = Council). Pao's rounds, S02, are timed
  to the dawn bell's after-ring. The midnight bells are the deadline: twelve tolls, and
  the film's whole night happens inside them (the film starts at the first bell and the
  sun rises on the twelfth, S15–S16 — see STORY.md, Timing).
- Letters are the town's internet and its conscience. The letter-rack, the tube Pao
  carries, the unopened Long Sleep letters in the vault (S04): a letter nobody has opened
  in twelve years is the film's way of saying a goodbye nobody has said.
- Cloth is wealth. Canvas awnings, patched coats, one red scarf. Wood is fuel and is
  counted; metal is tools and is counted louder. Toys are clockwork (Tuk) because batteries
  are shelf-dead.
- Children's jobs: dawn rounds, lantern lighting, crow-winding, ash-sweeping (a broom
  is a sceptre). Adults' jobs: furnace, vault watch, tide-table keeping — the two jobs
  Pao is apprenticed to and refuses, in that order.
- Names are kept on the tower door (Grandma's hand, S01 dressing): every Bell-Keeper
  since Year 1, Pao's name last and half-size, added in pencil. The film never shows the
  door in close-up; it is there for the pause-frame audience, like the PAO loft drawings.

## 7. Technology and materials (what may appear on screen)

Allowed: wood, canvas, rope, iron, copper, brass, glass mirrors, clockwork, candle/lantern
flame, coal, steam (a kettle whistle is a sound cue, S07), paper, crayon. The kit renders
matte, hand-made things beautifully and glossy sci-fi badly, so the world is maintained,
not futuristic: everything shiny was made before the Dimming and is polished by hand
(the bell, the mirror crown). Forbidden: screens, engines, electricity beyond a lamp's
glow, weapons of any kind, vehicles with motors (the sled is gravity; the convoy in S13 is
hand-sledges). The one anachronism the film owns proudly: Tuk's winding key fits the Sky
Gate crank, because the whole valley was wound from the same clock (S10).

## 8. Map (for the sets; north is away from the opening camera, +y)

                        SKY GATE RIDGE (far side)
                        [gate tower: furnace base -> stair -> crank deck -> mirror crown]
                                   ^
                                   | 220 m far slope (S13 convoy lights home)
        ASH SEA (the flats)        |
   sled slope down (S05)    RESERVOIR CRACK - plank bridge (S06)
                                   |
   RIDGE OVERLOOK (S03, S15-17)    |
        rim gap / road out         |
   EMBERFALL CRATER VALLEY         |
     Bell Tower loft (S01) -- market square (S02) -- Vault door east wall (S04)
     cold Heartfire under the square (mentioned, S02 dressing)

Screen geography rule: Pao travels away from camera and up for the whole night (town in
foreground-low, Gate high-far). Every wide shot keeps that vector so a child can follow the
journey with a finger. Reversals happen only in S12 (the Tide comes toward camera, at the
town) — the film's one deliberate compass-break, marking the moment the danger arrives home.

## 9. Timing — the twelve bells

The film's night is a clock the audience can hear:

- Bell 1 lands on S01 f0 (the rope wake). The Tide's ETA: "by the midnight bells".
- Tolls 2–4 pass inside S02–S04 (dawn rounds, overlook, vault).
- The sled, bridge and furnace (S05–S07) happen between tolls 5 and 8 — the score thins
  to wind, sled-scrape and breath so the night feels bigger.
- Tolls 9–11 are the climb, the gale and the crank (S08–S11): each toll covers a cut.
- Bell 12 is held until S15: the mirror beam strikes as the twelfth toll would fall,
  and Pao rings the handbell instead (S16) — the first sound of the new year is a child's
  bell, answering all twelve of the old ones. The score's title bells (S17) close the count.

## 10. Continuity numbers (canon; world.py carries them)

| Thing | Canon |
|---|---|
| Pao's height | 1.2 m to the ear-tops (PAO_TALL), as in the kit |
| Bell Tower loft floor | the loft set's z = 0; bell hangs 2.6 m above it |
| Bridge span / crack depth | 14 m / 6 m (BRIDGE_SPAN, CRACK_DEPTH) |
| Sled slope drop | 9 m over 38 m of slope (SLOPE_DROP, SLOPE_RUN) |
| Sky Gate tower height | crank deck 18 m, mirror crown centre 21.5 m (GATE_DECK, GATE_CROWN) |
| Ash Tide wall height (S12 wide) | 11 m at the town rim |
| Palette | world.py: ASH, BONE, RUST, EMBER, BELLGOLD, SCARF_RED, GATE_CYAN, FIRST_SUN |

Any shot that needs a number outside this table must put it here first.