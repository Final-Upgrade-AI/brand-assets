#!/usr/bin/env python3
"""Colour check for decks, pages and docs (Brand DNA, Nov 20 2026).

Usage: python3 scripts/check_colours.py FILE [FILE ...]

Flags:
  - the old pink #FF00B9 (and other off-palette pinks)
  - off-palette purples
  - pink and brand purple #812DFF used together on one line of CSS or markup
Exit code 1 if anything is flagged.

Embedded images (data: URIs) are skipped, so logo files don't trip it.
"""
import re
import sys

PALETTE = {"FF2DB6", "4A1985", "812DFF", "14101C", "E5B2D3", "FFFFFF", "000000"}
# Tints allowed alongside the palette
TINTS = {"F7F3FF", "E9D4FF", "F3ECFF", "FFF0F9", "FFF2FA", "F2F0F6"}


def hue_family(h):
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    if r > 200 and g < 120 and b > 120:
        return "pink"
    if b > 120 and r > 60 and g < 90 and b > r:
        return "purple"
    return None


def check(path):
    text = open(path, encoding="utf-8", errors="ignore").read()
    text = re.sub(r"data:[^\"')\s]+", "", text)
    issues = []
    for n, line in enumerate(text.splitlines(), 1):
        if "dna-allow" in line:
            continue  # deliberate examples, e.g. the "clown behaviour" demo
        line = re.sub(r"--[\w-]+\s*:\s*#[0-9a-fA-F]{6}", "", line)  # token definitions
        hexes = {h.upper() for h in re.findall(r"#([0-9a-fA-F]{6})\b", line)}
        for h in hexes:
            if h == "FF00B9":
                issues.append((n, f"old pink #{h}: use #FF2DB6"))
            elif h not in PALETTE and h not in TINTS and hue_family(h):
                issues.append((n, f"off-palette {hue_family(h)} #{h}"))
        if "FF2DB6" in hexes and "812DFF" in hexes:
            issues.append((n, "pink next to brand purple #812DFF: use dark purple #4A1985 as the offset"))
    return issues


def main():
    bad = 0
    for p in sys.argv[1:]:
        issues = check(p)
        if issues:
            bad = 1
            print(f"{p}:")
            for n, msg in issues[:50]:
                print(f"  line {n}: {msg}")
        else:
            print(f"{p}: colours OK")
    sys.exit(bad)


if __name__ == "__main__":
    main()
