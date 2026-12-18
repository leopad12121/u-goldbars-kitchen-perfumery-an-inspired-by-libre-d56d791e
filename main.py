"""Write the kitchen-perfumery recipe to entry.txt.

An original Libre-inspired blend for one 10g bottle,
weighed in grams from 10% dilutions so a kitchen scale
can measure every amount. Fixed text, same every run.
"""

import os

# The recipe moves in four parts: framing, weights,
# layering, and method with its safety notes.
FRAMING = (
    "Libre-inspired kitchen perfume, one 10g bottle "
    "(original blend, not the formula). Use 10% dilutions in "
    "perfumer's alcohol, weigh in grams: "
)
WEIGHTS = (
    "lavender 1.20, mandarin 0.60, blackcurrant 0.30, "
    "petitgrain 0.40, orange blossom 0.90, jasmine 0.70, "
    "musk 0.80, vanilla 0.60, cedar 0.50, "
    "ambergris accord 0.30, perfumer's alcohol 3.70. "
)
LAYERING = (
    "Top: mandarin, blackcurrant, petitgrain, half the "
    "lavender. Heart: remaining lavender, orange blossom, "
    "jasmine. Base: musk, vanilla, cedar, ambergris accord. "
)
METHOD = (
    "Add base to a clean glass vial, then heart, then top; "
    "add alcohol, cap, shake 30 seconds. Rest dark and cool "
    "7 days, shake daily; rest 3 more days. Patch-test one "
    "drop on inner elbow and wait 24 hours; stop if "
    "irritated. Keep away from flame; for personal use only."
)
ENTRY_TEXT = FRAMING + WEIGHTS + LAYERING + METHOD  # 748, cap 800


def recipe_folder():
    """Where the runner wants entry.txt written."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    folder = recipe_folder()
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as stream:
        stream.write(ENTRY_TEXT)
    # Compare the saved recipe with the intended one;
    # the character cap leaves little room for loss.
    with open(path, encoding="utf-8") as stream:
        saved = stream.read()
    assert saved == ENTRY_TEXT, "recipe was truncated on write"
    print(f"recipe written: {len(saved)} characters")


if __name__ == "__main__":
    main()
