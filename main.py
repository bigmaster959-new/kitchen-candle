"""Kitchen Candle: an original inspired-by Mahogany Teakwood recipe card.

Writes one beginner candle recipe (<=1000 chars) to /output/entry.txt.
Built only from the public notes: rich mahogany, black teakwood,
dark oak and frosted lavender. Not the proprietary formula.
"""

import os

TITLE = "Mahogany Teakwood, Kitchen-Poured (inspired-by, original blend)"

# One 200 ml / ~75 mm jar. Amounts are weighed, not spooned.
WAX_G = 170          # soy-coconut container wax
FRAGRANCE_G = 17     # 10% load on wax weight (17/170), within most soy limits
# Fragrance split sums to FRAGRANCE_G: woods lead, lavender only frosts.
BLEND = [
    ("rich mahogany fragrance oil", 6),
    ("black teakwood fragrance oil", 5),
    ("dark oak fragrance oil", 4),
    ("frosted lavender fragrance oil", 2),
]
WICK = "one CD-12 cotton wick (for a ~75 mm jar), stuck centred"


def recipe():
    lines = [TITLE, ""]
    lines.append(
        f"Makes one 200 ml jar (weigh on a kitchen scale): {WAX_G} g soy-coconut wax, "
        f"{FRAGRANCE_G} g fragrance (10% load), {WICK}."
    )
    blend = ", ".join(f"{g} g {name}" for name, g in BLEND)
    lines.append(f"Blend: {blend} = {FRAGRANCE_G} g. Woods lead; lavender is only a cool, frosted edge.")
    lines.append(
        "1) Stick the wick centred; warm the clean jar. Melt wax in a jug in a water bath, "
        "thermometer in, to 75-80C (167-176F); never over direct flame."
    )
    lines.append(
        "2) Off heat, cool to 65C (149F), add all fragrance, stir slowly 2 min so it binds, not pools."
    )
    lines.append(
        "3) At 57C (135F) pour slowly down the jar wall, peg the wick centred, leave 24 h undisturbed; "
        "top any sinkhole with reserved wax."
    )
    lines.append("Cure lidded 10-14 days before first burn for full scent throw.")
    lines.append(
        "Safety: trim wick to 5 mm before each burn, use a heatproof surface away from drafts, "
        "never leave unattended, stop at 10 mm of wax left."
    )
    return "\n".join(lines) + "\n"


def main():
    text = recipe()
    assert sum(g for _, g in BLEND) == FRAGRANCE_G
    assert 1 <= len(text) <= 1000, len(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars")


if __name__ == "__main__":
    main()
