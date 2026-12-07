"""Best AI Video Formula for Animation — make.fun entry.

Writes one text to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output):
a compact, repeatable formula for AI animation video — prompt template,
workflow, tool chain and settings that lock one character, one sound and
one look across every scene — applied to Milo the Orange Cat and the
Rain Lantern.
"""
import os
from pathlib import Path

TEXT = """FORMULA: LOCKED AI ANIMATION
PROMPT: [Pixar 3D, 9:16, 24fps, soft warm light] [Milo: small orange tabby, big green eyes, blue knitted scarf, seed 42, ref image] [scene: action + mood] [sound: soft rain, gentle piano, Milo's warm meow, one voice] [camera: slow push-in, no shake]
WORKFLOW: 1. character sheet + seed 42 + ref frame. 2. one prompt per scene, change only action and mood. 3. one voice per character, one music bed. 4. check frame 1 against the sheet. 5. last frame of each scene starts the next.
TOOLS: image model (sheet/ref) + video model (image-to-video) + voice model (locked voice) + ffmpeg, -14 LUFS.
MILO: S1 rain, lantern unlit, slow walk. S2 lantern glows gold, rain turns to sparkles. S3 friends under one umbrella, light shared. Same Milo, seed, and voice in every scene."""

MAX_CHARS = 1000


def main() -> None:
    if not (1 <= len(TEXT) <= MAX_CHARS):
        raise SystemExit(f"entry must be 1-{MAX_CHARS} chars, got {len(TEXT)}")
    if "Milo" not in TEXT or "seed 42" not in TEXT:
        raise SystemExit("formula must lock the character")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(target.read_text(encoding="utf-8"))
    print(f"chars: {len(TEXT)}")


if __name__ == "__main__":
    main()
