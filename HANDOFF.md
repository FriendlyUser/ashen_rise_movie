# Handing over — ASHEN RISE

Where the work stands, how to set up a computer, how to make (and finish making) the film,
how it is put together, and what is left to do. Read `film/ashen/STORY.md` for the film
itself and `film/ashen/REVIEW.md` for what Muse found in the pictures.

## Where it stands

**Done**

- The story bible: `BACKGROUND.md` (world), `CHARACTERS.md` (cast), `STORY.md` (the cut:
  17 shots, frame ranges, cues, sound, colour law). `FRAME_BY_FRAME.md` + `frames.csv`
  generated from the shot modules cover all 3,600 frames.
- The whole film as code: 17 shot modules, 6 Sculta sets, shape-built animated props
  (Tuk the crow, Skip the sled, handbell, key, scarf, tide bank, mirror petals, sun),
  adapted `moves.py` (from the PAO featurette), `world.py` canon numbers, score + sounds
  (110 layers laid on cues, 150.00 s).
- Checks pass locally (Windows, Python 3.12 for script checks / 3.13 + bpy 5.3.0 for renders):
  - `python film/ashen/validate_script.py --summary` — OK: 17 shots, 3,600 frames, 240 beats.
  - `python film/make.py ashen check` — "nothing wrong" (all shots, sets via Sculta, sound length).
  - `python film/test_kit.py` — 38 passed, 1 skipped (Inter absent locally), 1 failed then
    fixed (missing `film/.gdignore`, since created; see REVIEW.md Round 0).
- Every shot's draft stills rendered and Muse-reviewed (3 rounds; see REVIEW.md).
- The rough cut rendered and joined: film/.build/ashen/ashen_rough.mp4 — 150.00 s,
  640x360, H.264 yuv420p, AAC 48 kHz, 10.1 MB, -14.0 LUFS integrated (measured with
  ffmpeg ebur128). Sheets for the action shots reviewed (REVIEW.md, final pass). The
  rough is the watchable movie; the final-quality pass is next (below).

**Not done**

- The final-quality render (every frame, 1280x720 scaled to 1920x1080) has not been run to
  completion locally — it is 3,600 frames. Run it as `make.py ashen all`, or on GitHub via
  Actions -> "Make the movie" -> real (FILM=ashen in movie.yml). Budget: draft stills took
  ~1-2.2 s/frame at 960x540 on this 4-core-ish Windows PC; final frames (1280x720, 8 samples)
  will take several times that per frame, shot by shot, resumable by stamp.
- Nobody has watched the final render end to end. The rough cut was reviewed by sheet/stills
  and measured with ffprobe; play the final through once before upload.
- Titles locally fall back to Segoe UI Light (Inter not installed on this PC). GitHub's
  fonts-inter gives the intended Inter. Install InterDisplay-ExtraLight.otf + Inter-Light.otf
  locally if the exact title look matters.
- Not yet pushed anywhere: this folder is a fresh git repository (init + first commit made
  locally). Push to GitHub as its own repo (or copy film/ashen into panda_movie if preferred).

## Setting up a computer

Same kit as panda_movie (see ../panda_movie/HANDOFF.md for the Ubuntu recipe). On this
Windows PC it was:

    uv python install 3.13
    uv venv --python 3.13 .venv
    uv pip install --python .venv\Scripts\python.exe -r film\requirements.txt
    npm install -g sculta-3d@0.4.6        # Sculta, for the sets (must be on PATH, or set SCULTA)
    # ffmpeg on PATH for joining; Inter fonts optional locally (see above)

Run everything with `.venv\Scripts\python.exe` (Windows) or `.venv/bin/python` (POSIX).
Plain `python` (3.12 here) can run `list`, `check`, `validate_script.py`, `sound` and
`frame_by_frame.py` — the kit's no-Blender checks — but cannot render (bpy needs 3.13).

Gotchas learned the hard way (all fixed in code, listed so they stay fixed):

- Sculta files take `#` comments, never `//`.
- Windows console/default encoding is cp932 here: keep film/*.py and *.sculta pure ASCII
  (the kit reads sources with the locale encoding). Docs (.md) may be UTF-8.
- Sculta GLB parts arrive quaternion-turned: set `rotation_mode = "XYZ"` on every brought
  part before `place(..., turn=...)` or tick rotations (see sets/*.py and REVIEW.md).
- Props that are hidden until their cue must be `stage.hide()`d in dress(); an unplaced
  shape sits at the world origin in frame.
- Terrace/slope paths must be functions of the set's own ground line (sets/slope.py
  `ground_z`), smoothed over risers — a polyline through terrace middles sinks the sled.

## Making the film

    python film/make.py ashen list        the cut, cues and start times
    python film/make.py ashen check       everything checkable before a frame renders
    python film/make.py ashen sets        Sculta sets/props + a picture of each
    python film/make.py ashen stills      the moments each shot names, on sheets (REVIEW these)
    python film/make.py ashen rough       1 frame in 3 at 640x360 + sound: the rough cut
    python film/make.py ashen draft       every frame at 960x540 + sound
    python film/make.py ashen all         sound + final frames + cut + thumbnail (hours)
    python film/ashen/validate_script.py --summary

Shot order is in `film/ashen/film.py` (SHOTS). Frames are cached by stamp: change a shot,
its set or a shared move and only affected shots re-render. The rough/draft/final looks
live in kit/shoot.py LOOKS; this film sets final to 1280x720 x 8 samples in film.py SHOOT.

On GitHub: Actions -> "Make the movie" (test = rough in minutes; real = final, shots in
parallel, frames cached by stamp between runs), "Checks" on push/PR touching film/,
characters/ or .github/, "Keep the film" puts a finished run on a release.

## How it is put together

    film/kit/            the tools, copied unchanged from panda_movie (pose/render/sound)
    film/make.py         makes a film: list/check/sets/stills/frames/rough/draft/final/sound/cut/thumb/all
    film/hello/          the smallest film (kit test subject; keep it, test_kit uses it)
    film/ashen/
      STORY.md BACKGROUND.md CHARACTERS.md   the bibles (authority: story, world, cast)
      FRAME_BY_FRAME.md frames.csv           generated frame explanation (frame_by_frame.py)
      validate_script.py                     the numbers check (beats, tiling, cues, colour law)
      film.py                                the cut manifest: shots, seconds, titles, transitions
      world.py                               canon sizes/places/colours (BACKGROUND section 10)
      moves.py                               acting helpers adapted from the PAO feature (alive/walk/face/look_at)
      props.py                               animated props as origin-centred shapes + place_group
      score.py sounds.py                     the score, laid on CUES via film.at(...)
      shots/*.py                             one module per shot (FRAMES, SET, CUES, ACTION, act/camera/dress/tick)
      sets/*.py + *.sculta                   loft, street, ridge, slope, heartfire, gate
      REVIEW.md upload.md                    Muse's picture review; YouTube text
    characters/panda/    Panda as in panda_movie (kit reaches _source/make_frames.py)
    .github/             setup-film + Checks / Make the movie / Keep the film (FILM=ashen)

Shot-to-set map: S01 loft, S02 street, S03 ridge, S04 street (vault dressed), S05 slope,
S06 slope (bridge dressed), S07 heartfire, S08 loft (stair dressed), S09 gate, S10 gate,
S11 gate, S12 ridge (town wide), S13 slope, S14 gate, S15 ridge, S16 ridge, S17 gate.

## How this film was made (AI note)

Written and reviewed by Muse Ember only (opencode/muse-ember-1.1-free) at David Li's
direction. **Antigravity / agy-acp was deliberately not used** (quota); `.opencode/
opencode.json` in this folder pins every agent to the Muse model and loads no agy plugin.
The kit, Panda's model and the acting helpers are reused from panda_movie (Claude-written
there). No AI image/video/music/voice generator made any frame or sound (see README.md).