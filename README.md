[![make.fun](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/Vins1206/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/Vins1206/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

# Scene-Locked: The Milo Animation Formula

A complete, concrete, followable animation formula for Milo the Orange Cat and the Rain Lantern — prompt template, workflow, toolchain with settings, and a scene-by-scene application from the first rainy street to the lantern's glow. Milo's design, sound design and look stay locked across every scene.

## What it does

`main.py` (pure Python stdlib) writes the 994-character formula to `/output/entry.txt`. The formula locks Milo verbatim in every prompt (small orange tabby, cream chest/belly, dark-orange stripes, round ears, green eyes, pink nose, dark-tipped tail, 1:1.2 head:body), locks the sound (rain -18dB, lantern hum 120Hz sine -24dB, piano 60bpm, no dialogue), and applies it across 6 scenes, S1–S6, ending with Milo curled beside the glowing lantern.

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

No dependencies, no network. Output is UTF-8 text, 994 characters, within the 1–1000 gate.
