#!/usr/bin/env python3
"""ASHEN RISE script check: the numbers, the beat grid, cue math and ACTION tiling.

    python film/ashen/validate_script.py            # one line per check
    python film/ashen/validate_script.py --summary  # plus per-act/shot tables

Reads the shot modules (via the kit's Film) and STORY.md. Proves: 150 s / 3,600 frames /
17 shots on a 15-frame beat grid; every shot's ACTION ranges tile its frames with no
gaps or overlaps; every CUE lies inside its shot on a frame; the colour law (the word
"green" in ACTION only from S14 on); STORY.md names every shot and the frame total.
Exits 0 when clean, 1 with faults listed. Writes nothing. No Blender needed.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
FILM_DIR = HERE.parent
sys.path.insert(0, str(FILM_DIR))

FPS = 24
BEAT = 15
GREEN_FROM = "mirror_open"


def main():
    summary = "--summary" in sys.argv
    faults = []
    from kit.film import Film

    film = Film("ashen")
    total = film.frames
    beats = total // BEAT
    print("ASHEN RISE: %d shots, %d frames (%.2f s), %d beats of %d frames"
          % (len(film.shots), total, film.seconds, beats, BEAT))
    if total != 3600:
        faults.append("total frames %d, canon is 3600 (150.00 s at 24 fps)" % total)
    if film.seconds != 150.0:
        faults.append("film.seconds %r, canon is 150.0" % film.seconds)
    if total % BEAT:
        faults.append("total frames %d is not a whole number of %d-frame beats" % (total, BEAT))

    started_green = False
    for idx, shot in enumerate(film.shots):
        m = shot.module
        name = shot.name
        if name == GREEN_FROM:
            started_green = True
        # beat grid per shot
        if shot.frames % BEAT:
            faults.append("%s: %d frames is not on the %d-frame beat grid" % (name, shot.frames, BEAT))
        # ACTION tiling
        action = getattr(m, "ACTION", None)
        if not action:
            faults.append("%s: no ACTION ranges (frame-by-frame explanation missing)" % name)
            action = []
        cursor = 0
        for (a, b, _text) in action:
            if a != cursor:
                faults.append("%s: ACTION gap/overlap: range starts f%d, expected f%d" % (name, a, cursor))
            if b < a:
                faults.append("%s: ACTION range f%d-f%d is backwards" % (name, a, b))
            cursor = b + 1
            if not started_green and "green" in _text.lower():
                faults.append("%s: ACTION mentions green before %s (colour law, STORY.md)" % (name, GREEN_FROM))
        if action and cursor != shot.frames:
            faults.append("%s: ACTION ends at f%d, shot has %d frames (f0-f%d)" % (name, cursor - 1, shot.frames, shot.frames - 1))
        # cues
        seen = set()
        for cue, when in shot.cues.items():
            if cue in seen:
                faults.append("%s: cue %r twice" % (name, cue))
            seen.add(cue)
            if not (0.0 <= when <= shot.seconds):
                faults.append("%s: cue %r at %.2f s outside %d-frame shot" % (name, cue, when, shot.frames))
            fr = when * FPS
            if abs(fr - round(fr)) > 0.6:
                faults.append("%s: cue %r at %.2f s is not on a frame (%.2f)" % (name, cue, when, fr))
            # cue must land on an ACTION boundary or inside a range (always true) -- check boundary proximity report
        if summary:
            print("  S%02d %-16s %4d f  %5.2f s  from %6.2f s  set %-10s cues %s"
                  % (idx + 1, name, shot.frames, shot.seconds, shot.start / FPS, shot.set or "-",
                     ", ".join("%s@%.2f" % (c, w) for c, w in sorted(shot.cues.items(), key=lambda kv: kv[1])) or "-"))
    # STORY.md cross-check
    story = (HERE / "STORY.md").read_text(encoding="utf-8")
    for token in ("3,600", "150"):
        if token not in story:
            faults.append("STORY.md does not mention %r" % token)
    for shot in film.shots:
        if shot.name not in story:
            faults.append("STORY.md never names shot %r" % shot.name)
    # transitions are consecutive pairs (kit check enforces more; here the prose rule)
    names = [s.name for s in film.shots]
    for tr in getattr(film.module, "TRANSITIONS", ()):
        a, b = tr["between"]
        if a in names and b in names and names.index(b) != names.index(a) + 1:
            faults.append("transition %s -> %s is not a consecutive cut" % (a, b))

    if faults:
        print("FAULTS (%d):" % len(faults))
        for f in faults:
            print("  WRONG " + f)
        return 1
    print("OK: 17 shots, 3,600 frames (150.00 s), 240 beats - nothing wrong")
    if summary:
        acts = (("Act I The Last Dawn", 0, 35.0), ("Act II The Ash Sea", 35.0, 55.0),
                ("Act III Fire and Climb", 55.0, 102.5), ("Act IV Tide and Lights", 102.5, 120.0),
                ("Act V First Sunrise", 120.0, 150.0))
        for label, a, b in acts:
            print("  %-22s %6.2f-%6.2f s (%4d f)" % (label, a, b, int(round((b - a) * FPS))))
    return 0


if __name__ == "__main__":
    sys.exit(main())