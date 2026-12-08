#!/usr/bin/env python3
"""Milo Animation Formula: writes the scene-locked formula to /output/entry.txt."""
import os

ENTRY = (
    "MILO FORMULA - Scene-Locked\n"
    "LOCK (paste verbatim in every prompt): Milo, small orange tabby, cream chest/belly, "
    "dark-orange stripes, round ears, green eyes, pink nose, dark-tipped tail; "
    "proportions 1:1.2 head:body.\n"
    "TEMPLATE: [LOCK] + [scene action] + [rainy street, wet cobbles, warm lantern] "
    "+ camera + sound + '24fps, 16:9, seed 5198, no text, no extra cats'.\n"
    "WORKFLOW: 1 lock-sheet 6 poses; 2 storyboard 6 scenes x5s; 3 image first "
    "(Midjourney --seed 5198), then image-to-video Kling 2.1, motion 4/10, "
    "camera locked; 4 edit in CapCut, teal-orange LUT 35%, denoise; 5 QC: same stripes, "
    "eyes, tail in every frame, else re-roll same seed.\n"
    "SOUND (all scenes): rain loop -18dB, lantern hum 120Hz sine -24dB, piano 60bpm, "
    "no dialogue, one soft meow S4 only.\n"
    "SCENES: S1 rainy street, Milo finds dark lantern; S2 puddle reflection, ears back; "
    "S3 lantern flickers amber; S4 Milo carries it, rain eases; S5 glow spreads down street; "
    "S6 Milo curled beside glowing lantern, rain stops, warm light holds."
)


def main():
    out = "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {out} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
