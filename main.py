#!/usr/bin/env python3
"""Sauvage at Home: One DIY Recipe — writes the recipe to /output/entry.txt.

Kit anchor (RULES.txt): "A sealed scorer checks that /output/entry.txt is
UTF-8 text of 1 to 1000 characters, not only white space."
The recipe is a fixed string: every run writes identical bytes.
"""

import os

RECIPE = (
    "Sauvage at Home \u2014 10 mL EDP, 20% concentrate\n"
    "CONCENTRATE (40 drops = 2.0 mL). Mix base first, then heart, top last:\n"
    "Base: ambroxan 10% dilution 10 drops; vanillin 10% 5 drops; cedarwood 2 drops.\n"
    "Heart: lavender 6 drops; star anise 3; Sichuan pepper 3; nutmeg 2; rosemary 1.\n"
    "Top: bergamot FCF 8 drops.\n"
    "Rest the concentrate 48 h. Add 8 mL perfumer's alcohol (95% ethanol). "
    "Macerate 21 days, cool and dark, shaking daily in week 1. "
    "Chill 24 h, filter through a coffee filter, bottle in an amber-glass spray bottle. Rest 48 h before first wear.\n"
    "WHY IT WORKS: ambroxan + vanilla anchor the drydown; the peppered lavender "
    "heart sits on them; bergamot FCF opens fresh and bright with no phototoxicity risk.\n"
    "SAFETY: patch-test one diluted drop on the inner forearm, wait 24 h. "
    "Alcohol is flammable \u2014 no flame, mix with ventilation. "
    "Store cool, dark, labelled; use within 6 months; keep from children and pets."
)

INPUT_DIR = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    _ = INPUT_DIR  # No input data for this bounty; the recipe is fixed.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
