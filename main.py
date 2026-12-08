"""Scene-Locked: The Milo Animation Formula.

Writes the entry text to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os
from pathlib import Path

ENTRY = (
    "MILO & THE RAIN LANTERN FORMULA\n"
    "LOCK (verbatim every prompt): Milo,small orange tabby,head:body1:2,amber "
    "eyes,cream muzzle/chest,white left forepaw,3 forehead stripes,plum collar,"
    "copper bell,soft 3D fur #E8821E. Reject missing markers.\n"
    "FLOW: Flux Kontext sheet(front/side/3-4,seed731)>keyframe>Kling2.5 "
    "img2vid 16:9,1080p,24fps,5s,seed731,ref.85,motion4/10,CFG7. Neg:extra "
    "legs/cats,humans,text,recolour. Last frame=next first.\n"
    "PROMPT:[LOCK]+[action]+rainy cobbled street #24304D+[lantern state]+"
    "[camera]+2700K lantern vs blue rain,wet reflections,rim light.\n"
    "SOUND (build once,DaVinci): rain-20dB always;hum196Hz-28dB,swells when "
    "lit;felt piano E-G-B@72bpm;Milo=1 reused meow,no dialogue;duck-6dB.\n"
    "SCENES:1 dolly-in wide,awning,lantern dark.2 low track,white paw splashes "
    "puddle.3 close-up,lantern flickers on,hum+piano in.4 nudge,glow steadies,"
    "rain gold.5 crane up,warm pool widens.6 static wide,sleeps by lantern,rain eases.\n"
    "QC:overlay sheet30%,same LUT;regen failed scene only,seed+1."
)


def main() -> None:
    if not ENTRY.strip() or not 1 <= len(ENTRY) <= 1000:
        raise SystemExit(f"entry gate failed: {len(ENTRY)} chars")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    if target.read_text(encoding="utf-8") != ENTRY:
        raise SystemExit("read-back mismatch")


if __name__ == "__main__":
    main()
