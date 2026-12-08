"""Milo Animation Formula: write the scene-locked formula to /output/entry.txt.

Stdlib-only, deterministic: two runs produce byte-identical output.
"""

import os

ENTRY = """MILO FORMULA - Milo the Orange Cat and the Rain Lantern.

LOCK - start EVERY scene with: "Milo: orange tabby, white chest, green eyes, red scarf; head:body 1:1.2; same design every shot." SOUND LOCK: "Rain -18dB + lantern hum 220Hz + same piano motif throughout; no dialogue, only purrs/meows." LOOK LOCK: "Amber lantern vs blue rain; 35mm, shallow depth, slow dolly-in; teal-orange grade."

SCENES - 5s each, 24fps, 16:9, seed 7, cfg 7:
1 Rainy street: Milo under an awning; rain streaks, neon reflections.
2 Lantern found: Milo paws a glowing paper lantern in a puddle.
3 Lantern glow: lantern lights his face; rain slows, hum swells.
4 Home: Milo carries lantern home; warm window light, rain fades.

WORKFLOW: 1) Character sheet (3 refs, Midjourney) to Kling 1.6 image-to-video; 2) clips, same seed; 3) Topaz 4K; 4) Resolve: rain -18dB, hum 220Hz, piano loop, -14 LUFS; 5) Neg prompt: "extra limbs, changing fur, text, watermark"; 6) QC: freeze-frame scarf + eyes at every cut."""


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip() + "\n"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
