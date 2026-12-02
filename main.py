"""One-Pound Banana Cake: write the recipe to /output/entry.txt."""

import os

RECIPE = """One-Pound Banana Cake
1 lb (454 g) plain flour · 1 lb (454 g) soft butter · 1 lb (454 g) caster sugar · 1 lb (454 g) eggs, about 9, beaten · 1 lb (454 g) very ripe bananas, about 4, mashed.
Heat oven to 170°C (325°F). Butter and line a 23 cm round tin. Cream butter and sugar until pale and fluffy, about 4 minutes. Beat in eggs a little at a time, then fold in mashed bananas. Sift in flour in two goes, folding gently until just combined. Spoon into tin, level top, bake 55-65 minutes until a skewer comes out clean and top springs back. Cool 10 minutes in tin, then turn out.
Variations: Brown-butter pecan - brown the butter first, fold in 100 g toasted pecans. Spiced honey - swap 100 g sugar for honey, add 1 tsp cinnamon.
Tips: Moist crumb - use black-spotted soft bananas; under-ripe bananas dry the cake. Even rise - room-temperature eggs and butter; don't open the oven before 45 minutes. Banana flavour - mash bananas with 1 tsp lemon juice; the acid lifts the banana taste.
"""


def main():
    if len(RECIPE) > 1000:
        raise SystemExit(
            f"recipe is {len(RECIPE)} characters, over the 1000-character cap"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"Wrote /output/entry.txt ({len(RECIPE)} characters)")


if __name__ == "__main__":
    main()
