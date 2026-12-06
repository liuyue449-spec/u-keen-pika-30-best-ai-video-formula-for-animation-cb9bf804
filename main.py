"""Milo Formula: a compact, repeatable formula for AI animation video.

Writes the formula text to entry.txt inside the output directory
(MAKEFUN_OUTPUT_DIR when set, else /output). The text is 1-1000
UTF-8 characters, so it passes the competition gate.
Deterministic, stdlib only, no network, no clock, no randomness.
"""

import os

FORMULA = (
    "MILO FORMULA.\n"
    "TEMPLATE: [Style]+[Sheet]+[Action]+[Setting]+[Camera]+[Motion]+[Light]+[Sound]. "
    "Fill every slot; vary Action/Setting.\n"
    "CHARACTER: Milo, small orange tabby, big green eyes, blue scarf. "
    "Seed 4177 fixed. Ref (front+side) in every prompt. "
    "Reject frames where scarf/eyes/stripes differ; regen same seed.\n"
    "SOUND: Milo: one soft meow (M-MILO-01), never recast. "
    "Rain -18dB, piano 72 BPM, one motif. Voice -16 LUFS.\n"
    "QUALITY: 9:16, 1080x1920, 24fps, Pixar 3D, warm light, motion 0.6, no shake/morphing.\n"
    "WORKFLOW: 1 lock sheet+seed+ref. 2 write prompts. 3 gen S1, check it. "
    "4 S1 last frame = S2 ref. 5 gen S2/S3 same. 6 lay sound. 7 QC each scene.\n"
    "TOOLS: Kling image-to-video, ElevenLabs voice, CapCut assemble.\n"
    "SCENES: S1 Milo walks in rain, lantern unlit; rain+piano. "
    "S2 lantern lights warm gold, rain turns to sparkles, meow swells. "
    "S3 Milo shares light under one umbrella, piano returns.\n"
    "CARRY-OVER: each scene starts from the last frame before it, same sheet/seed/voice; "
    "drift = regen it.\n"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
