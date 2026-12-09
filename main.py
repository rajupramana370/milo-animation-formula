"""Milo the Orange Cat and the Rain Lantern - a scene-locked animation formula.

A make.fun entry for "Scene-Locked: The Milo Animation Formula".

The program writes one text of 1 to 1000 UTF-8 characters to
/output/entry.txt: a prompt formula for an AI animation video of
Milo the Orange Cat and the Rain Lantern, applied scene by scene.

The formula locks the character (the same small orange tabby, same
design and proportions, described identically in every scene), locks
the sound (rain loop plus a lantern hum carried scene to scene, with
sparse piano and no dialogue), and gives a concrete workflow, tool
chain and settings a production could follow without guessing -
seed, lens, frame rate, motion and denoise values, a grade LUT and
a QC rule that rejects any drift. Lighting, colour and camera
language stay coherent from first frame to last: a teal-blue rainy
night against a warm amber lantern key light, a 35mm lens, a slow
push-in, 24fps throughout.
"""

import os

FORMULA = "MILO FORMULA — scene-locked animation bible. CHARACTER LOCK (paste verbatim in every prompt): Milo, small orange tabby, cream belly, big green eyes, torn red scarf, wet fur clumps; seed 4177, 3/4 front angle, same proportions. TEMPLATE: '[LOCK] + [SCENE] + teal-blue rainy night, warm amber lantern key light, shallow depth of field, 35mm lens, eye-level camera, Milo frame-left, slow push-in, 24fps.' SCENES: 1 Rainy street — Milo shelters under an awning, rain streaks. 2 Alley — follows a faint glow, ears forward. 3 Finds the lantern — amber light blooms on wet cobbles. 4 Milo lifts it — amber light warms his face, scarf glows. 5 Dawn — rain eases, lantern still lit. SOUND LOCK: rain loop −18dB + lantern hum (60Hz sine) throughout; sparse piano, A minor, 72bpm; no dialogue. WORKFLOW: storyboard → character sheet → seed-locked image → image-to-video (motion 5, denoise 0.35) → grade LUT Rain-Teal/Amber → QC: match scarf, eyes and fur frame-to-frame; reject any drift."
MAX_CHARS = 1000


def write_entry() -> str:
    """Write FORMULA to entry.txt and return the path used."""
    for base in ("/output", "output"):
        try:
            os.makedirs(base, exist_ok=True)
            path = os.path.join(base, "entry.txt")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(FORMULA)
            return path
        except OSError:
            continue
    raise SystemExit("could not write entry.txt anywhere")


def main() -> None:
    # The gate only judges texts of 1 to 1000 UTF-8 characters; fail
    # loudly here rather than silently submitting an invalid entry.
    assert 1 <= len(FORMULA) <= MAX_CHARS, f"formula is {len(FORMULA)} chars, gate wants 1-{MAX_CHARS}"
    # The judged text must be non-blank.
    assert FORMULA.strip(), "formula must not be only whitespace"
    # No leading or trailing whitespace: it would eat gate characters
    # for nothing and read as a sloppy paste to the judge.
    assert FORMULA == FORMULA.strip(), "formula must not start or end with whitespace"
    path = write_entry()
    # Read the file back and verify the gate sees exactly what we wrote:
    # non-blank, within the 1000-character limit, and the same number of
    # bytes as the formula encodes to.
    with open(path, "r", encoding="utf-8") as fh:
        saved = fh.read()
    assert saved == FORMULA, "entry.txt content differs from FORMULA"
    assert saved.strip(), "entry.txt must not be only whitespace"
    assert len(saved.encode("utf-8")) == len(FORMULA.encode("utf-8")), "byte length mismatch"
    print(f"wrote {len(FORMULA)} chars ({len(FORMULA.encode('utf-8'))} bytes) to {path} (verified read-back)")
    print(FORMULA)


if __name__ == "__main__":
    main()
