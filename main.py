#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula.

Writes the formula to /output/entry.txt (gate: 1-1000 UTF-8 chars).
"""
import os

ENTRY = """MILO FORMULA - scene-locked animation.

LOCK - paste verbatim into every scene prompt: Milo, orange tabby, cream belly, white chin, green eyes, pink nose, folded left ear, red collar with brass lantern tag; head 1/3 body, tail = body. Rainy night, teal street, amber lantern glow, 35mm, film grain.

TEMPLATE: [LOCK] + Scene: <action> + Camera: <shot> + Light: <source> + Sound: <bed> + Motion: <speed>.

SOUND: rain bed -18dB, lantern hum 220Hz sine -24dB, piano C-E-G, no dialogue; purr on close-ups only.

WORKFLOW: 1) char sheet (Midjourney v6 --ar 16:9 --seed 4242) 2) animate (Runway Gen-4, 5s, seed 4242, camera locked, motion 3/10) 3) upscale (Topaz 4K, denoise 20) 4) mix (DaVinci Fairlight) 5) QC: reject shots where ear, collar, eyes or glow differ.

SCENES: 1 Rainy street - Milo under awning, wide shot. 2 Alley - follows the glow, tracking shot. 3 Lantern found - close-up, hum swells. 4 Glow spreads - street warms, crane up. 5 Home - Milo asleep by the lantern, fade out."""

def main():
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text.encode("utf-8")) <= 1000, f"entry is {len(text.encode('utf-8'))} bytes"
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")

if __name__ == "__main__":
    main()
