#!/usr/bin/env python3
"""Best AI Video Formula for Animation -- Lock Character, Sound & Quality.

Writes the formula to /output/entry.txt (gate: 1-1000 UTF-8 chars).

The formula: one character sheet + one fixed seed + one reference image
carried into every scene prompt (character lock); one named voice per
character, one SFX level and one music plan across scenes (sound lock);
one resolution, one style and fixed motion settings (quality lock). It is
applied scene by scene to the bounty example, Milo the Orange Cat and
the Rain Lantern, so another creator can rerun it tomorrow and get the
same cat, the same sound and the same look in every scene.

Pure Python standard library only; deterministic; no network, no input.
"""

import os

ENTRY = """AI VIDEO FORMULA: LOCK CHARACTER, SOUND, QUALITY
CHARACTER LOCK: sheet 'Milo: small orange tabby, big green eyes, blue knitted scarf, round face'; milo_ref.png + seed 42 in EVERY scene prompt; never reword the sheet.
PROMPT TEMPLATE: '[Milo sheet], [action], [setting], Pixar-style 3D, 9:16, 24fps, soft warm light, [camera move], seed 42, ref milo_ref.png'.
TOOLS: Pika 2.2 (video, seed 42, 720p, 24fps) + ElevenLabs voice 'WarmTom' + CapCut (mix).
SOUND LOCK: voice = WarmTom only; SFX rain loop -18dB every scene; score gentle piano 80bpm C major, +3dB when lantern lights.
WORKFLOW: 1 sheet+ref 2 gen scene 3 compare vs sheet 4 re-gen if drift 5 repeat same seed/ref/voice 6 assemble.
SCENES (Milo & the Rain Lantern): S1 Milo walks in gentle rain, lantern unlit, push-in. S2 lantern glows warm gold, rain turns to sparkles, slow orbit. S3 Milo shares light with friends under one umbrella, wide shot.
CARRY-OVER: seed 42, ref, WarmTom, piano never change; verify scarf/eyes/voice each scene."""


def main():
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print("wrote %s (%d chars, %d bytes)" % (out_path, len(ENTRY), len(ENTRY.encode("utf-8"))))


if __name__ == "__main__":
    main()
