#!/usr/bin/env python3
"""Write one beginner perfume recipe (<=1000 chars) to /output/entry.txt."""

import os
from pathlib import Path

ENTRY = """Kitchen Perfumery: Inspired by Black Opium (30 g, ~20% EDP)

Notes: black coffee, vanilla, jasmine, orange blossom, pear, pink pepper, patchouli, cedar.

Weigh (0.1 g kitchen scale):
- perfumer's alcohol 24.0 g
- coffee absolute 1.4 g
- vanilla absolute 1.2 g
- ethyl vanillin 0.3 g
- jasmine absolute 0.7 g
- orange blossom absolute 0.6 g
- pear accord 0.5 g
- pink pepper essential oil 0.2 g
- patchouli essential oil 0.6 g
- cedarwood essential oil 0.5 g
Total 30.0 g (6.0 g concentrate).

Method: Dissolve ethyl vanillin in the alcohol in a clean glass first. Add absolutes, accord and oils; stir until uniform. Pour into a dark glass bottle, cap tightly. Macerate 2 weeks cool and dark, shaking gently daily, then rest 1 more week. Filter any sediment.

Safety: Patch-test one drop inside the elbow, wait 24 hours, stop if irritated. Flammable: keep from flame. Avoid eyes/broken skin; do not ingest. Check supplier/IFRA limits for each material."""


def main() -> None:
    if not 1 <= len(ENTRY) <= 1000:
        raise ValueError(f"ENTRY must be 1-1000 characters, got {len(ENTRY)}")
    out = Path(os.environ.get("ENTRY_OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    read_back = out.read_text(encoding="utf-8")
    if read_back != ENTRY:
        raise RuntimeError("Read-back check failed: file content differs from ENTRY")
    print(f"Wrote {len(ENTRY)} characters to {out}")


if __name__ == "__main__":
    main()
