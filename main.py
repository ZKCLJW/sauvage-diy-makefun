"""Sauvage at Home: One DIY Recipe.

Writes the recipe to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Standard library only; no network; deterministic.
"""

import os

RECIPE = (
    "Sauvage at Home \u2014 inspired-by EDP, 25 mL at 20%.\n"
    "\n"
    "Concentrate (5 mL). Top: Calabrian bergamot oil, 40 drops (2.0 mL). "
    "Heart: lavender oil, 24 drops (1.2 mL); Sichuan pepper CO2 extract, "
    "8 drops (0.4 mL); star anise oil, 6 drops (0.3 mL). "
    "Base: ambroxan, 0.5 g; vanilla absolute, 12 drops (0.6 mL).\n"
    "\n"
    "Method: 1. Dissolve the ambroxan in 2 mL warm perfumer's alcohol. "
    "2. In an amber glass bottle add base, then heart, then top; pour in the "
    "ambroxan solution and swirl. 3. Macerate 4 weeks in a cool, dark cupboard, "
    "shaking gently twice a week, then filter through a coffee filter if the "
    "blend looks cloudy. 4. Add the remaining 18 mL perfumer's alcohol "
    "(190 proof) to reach 25 mL \u2014 an eau de parfum at 20% fragrance.\n"
    "\n"
    "Safety: patch-test first \u2014 1 drop diluted on the inner forearm, wait "
    "24 hours. Alcohol is flammable: no flame or heat nearby, and mix with a "
    "window open. Bergamot is phototoxic: keep sprayed skin out of the sun for "
    "12 hours. Store upright, cool and dark, away from children and pets."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    n = len(RECIPE)
    assert 1 <= n <= 1000, f"entry is {n} characters, must be 1-1000"
    print(f"wrote {path} ({n} characters)")


if __name__ == "__main__":
    main()
