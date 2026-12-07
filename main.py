#!/usr/bin/env python3
"""AI animation video formula: Milo the Orange Cat and the Rain Lantern.

Writes the formula text to /output/entry.txt (or $OUTPUT_DIR/entry.txt).
"""

import os

FORMULA = (
    "FORMULA: Milo the Orange Cat and the Rain Lantern. "
    "TEMPLATE: '[CHAR]+[ACTION]+[SETTING]+[LIGHT]+[MOOD] | Pixar 3D, 9:16, 24fps, seed 4217, smooth motion'. "
    "WORKFLOW: 1) lock sheet; 2) ref image; 3) prompt scenes; 4) generate, fixed seed; 5) best take; 6) sound; 7) grade. "
    "TOOLS: Midjourney ref, Runway Gen-4 video, ElevenLabs voice, CapCut edit, Suno score. "
    "CHAR LOCK: Milo = small orange tabby, big green eyes, blue knitted scarf; same sheet, seed 4217, ref image (img2img 0.7) every scene. "
    "SOUND LOCK: Milo's warm meow = one locked ElevenLabs voice; rain -18dB, piano 80bpm, sparkle chime at lantern light. "
    "QUALITY LOCK: 1080x1920, 24fps, Pixar 3D, soft warm light, motion 0.4, no in-scene cuts. "
    "SCENES: 1) Milo walks alone in rain, lantern unlit. 2) Lantern glows gold, rain turns to sparkles, Milo looks up. 3) Milo shares light with friends under one umbrella. "
    "CARRY-OVER: seed 4217 + ref image + last frame starts the next scene; check scarf, eyes, lantern every take."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORMULA)
    print(f"wrote {path}: {len(FORMULA)} chars")


if __name__ == "__main__":
    main()
