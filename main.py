"""Write the selected beginner perfume recipe to MAKEFUN_OUTPUT_DIR/entry.txt."""

import os
from pathlib import Path


ENTRY = """Black Coffee, Vanilla & White Flowers (30.00 g; 15% concentrate; finished size about 35 ml)

Weigh on a 0.01 g scale: vanillin (vanilla) 1.20 g; coffee CO2 extract (black coffee) 0.80 g; jasmine absolute and orange blossom absolute (white flowers) 0.35 g each; ethyl 2-methylbutyrate (pear) 0.15 g; pink pepper CO2 0.20 g; patchouli oil 0.60 g; cedarwood oil 0.85 g; 96% perfumer's ethanol 25.50 g. Total: 30.00 g (4.50 g concentrate). Label with date: 2026-12-18.

In clean glass, combine vanillin and ethanol; loosen in a warm-water bath away from flame, never heat alcohol directly. Add woods, flowers, then coffee, pepper, and pear. Swirl and seal. Macerate 2 weeks cool and dark, shaking daily week one; cure 1–2 weeks.

Flammable: keep from heat, sparks, and flames. Avoid eyes and broken skin. Test on a strip before skin. Patch-test inner elbow and wait 24 hours; stop if irritated. Follow supplier skin-use guidance and IFRA limits; do not exceed any limit."""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
