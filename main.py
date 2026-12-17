"""Write the iced matcha latte recipe to the entry file.

Every quantity is in grams, the whisk and the layering
are separate numbered steps, and the one tip is the
water temperature that keeps ceremonial matcha sweet.
Milk is three times the water, so melting ice cannot
thin the drink into green water.
"""

import os

TITLE = "Iced Matcha Latte (1 glass)\n"
# One part matcha to fifteen parts water, whisked thick.
GRAMS = "4g ceremonial matcha, 60g water at 75°C, 10g sugar, "
GRAMS += "180g cold milk, 120g ice.\n"
WHISK = "1. Whisk matcha, sugar and water in a fast M for 30 seconds "
WHISK += "until glossy foam forms, no clumps.\n"
LAYER = "2. Put ice in a glass, pour in milk, then slowly pour matcha "
LAYER += "over the back of a spoon so it layers on top.\n"
TIP = "Tip: 75°C, never boiling, water keeps matcha sweet and vivid; "
TIP += "stir once before drinking."
RECIPE = TITLE + GRAMS + WHISK + LAYER + TIP


def main() -> None:
    """Write the recipe with no trailing newline."""
    # The gate allows 1 to 500 characters of real text.
    assert 1 <= len(RECIPE) <= 500 and RECIPE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(RECIPE)


if __name__ == "__main__":
    main()
