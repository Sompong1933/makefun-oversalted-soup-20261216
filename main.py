"""Save the Oversalted Soup: one rescue plan, written to /output/entry.txt.

Gate: UTF-8 text, 1-780 characters; the brief also caps the plan at
120 words, numbered steps with amounts and times, ordinary staples,
no brands or links, ending with one line on why it works.

Strategy: do not rely on the potato myth. Swap part of the salty broth
for unsalted liquid and quick vegetables (real dilution), keep the
removed soup for tomorrow so nothing is wasted, then blunt the
remaining salt perception with fat, acid and a little sweetness.
"""

import os

PLAN = """1. Ladle 900ml soup into a jug; chill it for tomorrow's rice, freeing room without binning flavour (2 minutes).
2. Stir in 900ml hot water, 2 grated carrots, 180g frozen peas, 150g tiny-diced potato and 1 tablespoon tomato paste. Simmer 11 minutes, until potato softens.
3. Add 150ml cream or yogurt, 1 teaspoon sugar, 2 teaspoons lemon juice and black pepper; warm 2 minutes, do not boil.
4. Taste a cooled spoonful. Still harsh? Stir in hot water 100ml at a time, tasting between additions; scatter parsley, serve with bread.
Why: swapping salty broth for unsalted liquid and vegetables dilutes every spoonful, while fat, acid and sweetness blunt salt's bite."""


def main() -> None:
    text = PLAN + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        # Local runs may not have a writable /output; stdout still carries it.
        pass
    print(PLAN)


if __name__ == "__main__":
    main()
