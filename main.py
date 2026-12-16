#!/usr/bin/env python3
"""Writes the kitchen-candle entry text for the make.fun bounty."""

import os

# The recipe card itself, composed for this competition. The fragrance
# goes in at 65C, not at the 80C melt point, so the lavender top note
# survives instead of flashing off in the jug.
CARD = """Mahogany Teakwood, kitchen version: my own blend from the public notes (rich mahogany, black teakwood, dark oak, frosted lavender).
One 220 g jar candle.
You need: 200 g soy container wax; fragrance oils, 16 g total (8% load): mahogany-type 6 g, black teakwood 5 g, dark oak 3 g, frosted lavender 2 g; one CD-12 cotton wick with tab (about 1 g); heat-safe 240 ml jar.
1. Stick the wick tab to the jar's centre; hold the wick straight with a peg across the rim.
2. Melt the wax in a jug in simmering water to 80C; keep it off direct flame.
3. Off the heat, at 65C, stir in the 16 g fragrance blend for a full minute so it binds.
4. At 55C pour slowly into the jar, tap the sides to free bubbles, and check the wick stays centred.
5. Cool undisturbed 24 hours, then lid the jar and cure 7 days before first light; the woods deepen as it rests.
Burn safety: trim the wick to 5 mm before every burn, and never leave the lit candle unattended or burning longer than 4 hours."""

CEILING = 1000


def emit_card() -> int:
    """Check the card fits the gate, then write it to the output folder."""
    size = len(CARD)
    if not 1 <= size <= CEILING:
        raise SystemExit(f"card is {size} characters, outside 1..{CEILING}")
    target_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(target_dir, exist_ok=True)
    with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(CARD)
    return size


if __name__ == "__main__":
    print(f"wrote entry.txt ({emit_card()} characters)")
