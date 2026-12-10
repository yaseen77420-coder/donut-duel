#!/usr/bin/env python3
"""Entry for "Donut Duel: Recipes Go Head to Head".

Writes one donut recipe (at most 1000 characters) to /output/entry.txt:
exact amounts, a method with times and temperatures, and a glaze.
Standard library only, no network, reads nothing.
"""

import os

MAX_CHARS = 1000  # the sealed scorer's limit for this bounty

RECIPE = (
    "Brown Butter Glazed Donuts (makes 12)\n\n"
    "Dough: 500g bread flour, 7g instant yeast, 60g sugar, 10g salt, "
    "2 eggs, 180ml warm milk (40C), 60g soft butter. Mix, knead 8 min "
    "until smooth. Rise 1 hr until doubled. Roll to 1.5cm, cut 12 rings "
    "(8cm cutter, 3cm hole). Rise 30 min.\n\n"
    "Fry: oil at 175C, 60-75 sec per side until golden. Drain on a rack.\n\n"
    "Glaze: 120g icing sugar, 30g brown butter, 2 tbsp milk, 1 tsp "
    "vanilla. Dip warm donuts, set 10 min.\n\n"
    "Why it works: warm milk wakes the yeast, the double rise keeps them "
    "light, and 175C fries the outside crisp before the inside dries out."
)

assert RECIPE.strip(), "entry must not be only white space"
assert 1 <= len(RECIPE) <= MAX_CHARS, f"entry must be 1-{MAX_CHARS} characters"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
