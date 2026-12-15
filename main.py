import os
from pathlib import Path

TEXT = """Kitchen perfumery inspired by La Vie Est Belle's public notes: an original blend, not the proprietary formula. Makes 30.00 g; weigh cosmetic-grade oils/accords on a centigram scale.
Top: blackcurrant bud 0.30 g, pear accord 0.60 g. Heart: iris (orris) 0.75 g, jasmine absolute 0.75 g, orange blossom 0.45 g. Base: praline accord 1.20 g, vanilla absolute 0.90 g, patchouli 0.45 g, tonka bean 0.60 g. Perfumer's alcohol 24.00 g. Total 30.00 g.
In an amber bottle add base, then heart, then top; swirl 1 minute. Add alcohol, cap, shake. Macerate cool and dark 14 days, shaking daily; rest 3 days, coffee-filter if cloudy, decant to a spray bottle. Best from week 3, once iris and praline settle.
Safety: patch-test one spray inside the elbow, wait 24 hours, stop use if irritation occurs."""


def main() -> None:
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
