#!/usr/bin/env python3
"""Write the Santal-inspired kitchen perfumery formula to entry.txt.

Deterministic: always emits exactly the same text, both to stdout and
to entry.txt inside the grader output directory (MAKEFUN_OUTPUT_DIR,
default /output). The formula is an original inspired-by recipe, not
the original Santal 33 formula. After writing, the file is read back
and verified byte-for-byte.
"""

import os

ENTRY = """Santal-inspired batch — 10.00 g concentrate (not the original formula). Weigh on a 0.01 g scale, base first. Creamy sandalwood leads, with dry cedar, powdery iris and a leather-smoke trail.
TOP: cardamom CO2 0.35 g, violet leaf absolute (10% in DPG) 0.40 g, bergamot FCF 0.25 g.
HEART: methyl ionone gamma 0.80 g, orris butter (15% irones) 0.20 g, papyrus/cypriol oil 0.40 g.
BASE: Javanol 1.90 g, Sandalore 1.30 g, Virginia cedarwood 1.60 g, Iso E Super 1.90 g, ambroxan 0.50 g, birch tar (10% in DPG) 0.20 g, ethylene brassylate 0.20 g. Total 10.00 g.
Mix: warm in hand-hot water until solids melt; stir 2 min, rest sealed 48 h, stir again.
Dilute 20%: 10.00 g concentrate + 40.00 g perfumer's alcohol (96% ethanol) = 50 g eau de parfum. Macerate dark and cool 4 weeks, shaking weekly; chill 24 h, paper-filter, rest 1 week then bottle.
Safety: patch-test 1 spray on inner elbow, wait 48 h; stop if red or itchy. Flammable; keep from eyes, broken skin, children and flame. Do not ingest."""

# Gram weights in the order they appear in the formula.
WEIGHTS = [0.35, 0.40, 0.25, 0.80, 0.20, 0.40,
           1.90, 1.30, 1.60, 1.90, 0.50, 0.20, 0.20]


def self_check(entry: str) -> None:
    """Assert the gate (1-1000 chars) and every required element."""
    assert 1 <= len(entry) <= 1000, "entry must be 1 to 1000 characters"
    assert entry.strip() == entry, "entry must not pad with whitespace"
    for marker in ("TOP:", "HEART:", "BASE:", "Total 10.00 g",
                   "Dilute 20%:", "Macerate", "Safety: patch-test"):
        assert marker in entry, f"missing {marker}"
    assert abs(sum(WEIGHTS) - 10.00) < 1e-9, "weights must total 10.00 g"
    assert abs(10.00 / (10.00 + 40.00) - 0.20) < 1e-9, "20% dilution"


def write_entry(entry: str) -> str:
    """Write the entry to entry.txt in the output dir; return its path."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(output_dir):
        os.makedirs(output_dir)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry + "\n")
    return entry_path


def read_back_check(entry_path: str, entry: str) -> None:
    """Read entry.txt back and assert it matches the entry exactly."""
    with open(entry_path, "rb") as handle:
        raw = handle.read()
    assert raw == (entry + "\n").encode("utf-8"), "read-back mismatch"
    assert 1 <= len(raw.decode("utf-8").strip()) <= 1000, "over the limit"


def main() -> None:
    self_check(ENTRY)
    entry_path = write_entry(ENTRY)
    read_back_check(entry_path, ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
