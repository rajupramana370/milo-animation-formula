# Milo the Orange Cat and the Rain Lantern — Scene-Locked Animation Formula

[![make.fun bounty](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/rajupramana370/milo-animation-formula/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/rajupramana370/milo-animation-formula/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

A scene-locked prompt formula for an AI animation video of Milo the Orange Cat and the Rain Lantern, applied scene by scene. It locks the character — the same small orange tabby, same design and proportions, described identically in every scene — locks the sound (a rain loop plus a lantern hum carried scene to scene, sparse piano, no dialogue), and gives a concrete workflow, tool chain and settings a production could follow without guessing: seed, lens, frame rate, motion and denoise values, a grade LUT, and a QC rule that rejects any drift. Lighting, colour and camera language stay coherent from first frame to last: a teal-blue rainy night against a warm amber lantern key light, a 35mm lens, an eye-level camera, a slow push-in, 24fps throughout.

The entry's formula: **"MILO FORMULA — scene-locked animation bible. CHARACTER LOCK (paste verbatim in every prompt): Milo, small orange tabby, cream belly, big green eyes, torn red scarf, wet fur clumps; seed 4177, 3/4 front angle, same proportions. TEMPLATE: '[LOCK] + [SCENE] + teal-blue rainy night, warm amber lantern key light, shallow depth of field, 35mm lens, eye-level camera, Milo frame-left, slow push-in, 24fps.' SCENES: 1 Rainy street — Milo shelters under an awning, rain streaks. 2 Alley — follows a faint glow, ears forward. 3 Finds the lantern — amber light blooms on wet cobbles. 4 Milo lifts it — amber light warms his face, scarf glows. 5 Dawn — rain eases, lantern still lit. SOUND LOCK: rain loop −18dB + lantern hum (60Hz sine) throughout; sparse piano, A minor, 72bpm; no dialogue. WORKFLOW: storyboard → character sheet → seed-locked image → image-to-video (motion 5, denoise 0.35) → grade LUT Rain-Teal/Amber → QC: match scarf, eyes and fur frame-to-frame; reject any drift."** A formula a stranger could run without asking a question.

## Run it

```sh
python3 main.py
```

The program writes the formula to `/output/entry.txt` (falling back to `./output/entry.txt` when `/output` is not writable) and prints it.

---

Entered in the [Scene-Locked: The Milo Animation Formula](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?ref=raju-pramana) bounty on make.fun.
