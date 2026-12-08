# milo-animation-formula-entry

[![make.fun · u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/competitions/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/giber76/milo-animation-formula-entry/rank.svg)](https://make.fun/competitions/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/giber76/milo-animation-formula-entry/reward.svg)](https://make.fun/competitions/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

Entry for [Scene-Locked: The Milo Animation Formula](https://make.fun/competitions/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
on make.fun — the formula a studio could hand to a model: a prompt template,
a workflow, the tool chain and its settings, and a scene-by-scene application
to Milo the Orange Cat and the Rain Lantern.

## How it works

`main.py` writes the formula to `/output/entry.txt` (988 bytes, inside the
1–1000 character gate). The formula packs all five judging criteria into one
runnable text:

- **LOCK** — a verbatim character block pasted into every scene prompt
  (orange tabby, cream belly, white chin, green eyes, pink nose, folded left
  ear, red collar with brass lantern tag; head 1/3 of body, tail = body),
  plus the fixed look: rainy night, teal street, amber lantern glow, 35mm,
  film grain.
- **TEMPLATE** — `[LOCK] + Scene + Camera + Light + Sound + Motion`, so every
  scene is built from the same slots.
- **SOUND** — rain bed −18dB, lantern hum 220Hz sine −24dB, piano C–E–G, no
  dialogue; purr on close-ups only.
- **WORKFLOW** — character sheet (Midjourney v6, seed 4242) → animate
  (Runway Gen-4, 5s, seed 4242, camera locked, motion 3/10) → upscale
  (Topaz 4K, denoise 20) → mix (DaVinci Fairlight) → QC that rejects any
  shot where ear, collar, eyes or glow differ.
- **SCENES** — five shots from the first rainy street to the lantern's glow:
  Rainy street, Alley, Lantern found, Glow spreads, Home.

## Run it

```sh
python3 main.py   # writes /output/entry.txt
```
