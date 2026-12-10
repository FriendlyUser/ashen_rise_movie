# ASHEN RISE — a coming-of-age film at the end of the world

*ASHEN RISE* is a 150-second wordless animated short made with the film kit from
[PAO: 5,000 Years Above Earth](../panda_movie) (in the sister repository
`FriendlyUser/panda_movie`, folder `film/`), reusing its Panda, its tools and its manner —
but telling a different story: on the last night of the world, a 12-year-old bell-runner
must cross a sea of ash, light a dead tower's lamp, and ring the first sunrise his town
has ever seen, before the Ash Tide buries Emberfall at the twelfth bell.

    film/ashen/STORY.md            the master cut: 17 shots, every frame range, cue, sound,
                                   colour law and continuity rule (start here for the film)
    film/ashen/BACKGROUND.md       the world bible: the Sky-Fire, Emberfall, the Sky Gate,
                                   the Ash Tide, the twelve bells, canon numbers
    film/ashen/CHARACTERS.md       the cast bible: Pao, Grandma Wren, Mara, Tuk the
                                   clockwork crow, the Council, the town — and how each is
                                   staged with one rig, props, pictures and sound
    film/ashen/FRAME_BY_FRAME.md   every frame range explained (generated from the shot
                                   modules by film/ashen/frame_by_frame.py; frames.csv has
                                   one row per frame, 3,600 rows)
    film/ashen/REVIEW.md           Muse's review of the rendered stills, round by round,
                                   with faults found and fixed (and faults accepted)
    film/ashen/upload.md           what goes up to YouTube with the film
    HANDOFF.md                     where the work stands and how to carry it on

The film, in numbers: **150.00 s, 3,600 frames at 24 fps, 17 shots, 240 beats** (every cut
on a 15-frame beat at 96 bpm), 1920x1080 finished, wordless, sound made by code.

## Making it

This folder is a copy of the panda_movie film kit (kit, make.py, test_kit.py, hello) plus
the new film `film/ashen/` and Panda's character folder, so it stands on its own:

    uv python install 3.13
    uv venv --python 3.13 .venv
    uv pip install --python .venv\Scripts\python.exe -r film\requirements.txt
    .venv\Scripts\python.exe film\make.py ashen check     # nothing must be wrong
    .venv\Scripts\python.exe film\make.py ashen stills    # review sheets first, always
    .venv\Scripts\python.exe film\make.py ashen rough     # the rough cut (1 frame in 3)
    .venv\Scripts\python.exe film\make.py ashen all       # the finished film (hours)

Sculta (0.4.6, `npm install -g sculta-3d@0.4.6`) must be on the PATH; ffmpeg joins the cut.
On GitHub, the "Make the movie" workflow (`.github/workflows/movie.yml`, FILM=ashen) renders
test (rough) or real (final) and leaves the film as a downloadable artifact; "Checks" runs
test_kit.py, this film's check, and validate_script.py.

    python film/ashen/validate_script.py --summary   # the script numbers, no Blender needed
    python film/ashen/frame_by_frame.py              # regenerate FRAME_BY_FRAME.md + frames.csv

Everything made goes into `film/.build/` (not kept in git).

## Licence

The code is free software under the **GNU GPL v3** (see `LICENSE` and `film/LICENSE`),
exactly as in panda_movie: the kit, make.py, workflows, and this film's scripts (shots,
sets, props, sounds) are GPL-3.0-or-later. Not under that licence: the rendered film, the
story/cut texts (STORY.md, BACKGROUND.md, CHARACTERS.md, upload.md, this README,
HANDOFF.md, REVIEW.md), and Panda (characters/panda/) with its design and model.
Copyright (c) 2026 David Li.

## How AI was used

Muse Ember (opencode/muse-ember-1.1-free), in a session David Li started and steered,
wrote the story bibles, every shot/set/prop/sound script, and reviewed the rendered stills
(REVIEW.md). **No Antigravity / agy-acp was used at any point** — by instruction, to save
quota; this folder's `.opencode/opencode.json` therefore carries no agy plugin and every
agent is pinned to the Muse model. The film kit and Panda's model are reused from
panda_movie (Claude-written there, as that repository records). No AI image, video, music
or voice generator made any frame or sound: every frame is Blender-rendered from code,
every sound is synthesized from sine waves and noise (kit.sound). Panda's design follows an
AI-generated reference picture supplied by David Li, as recorded in panda_movie; no pixel
of it is in the film.