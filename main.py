"""Baccarat Rouge 540 at Home: one DIY inspired-by recipe.

Writes the recipe to entry.txt. Python stdlib only. Deterministic:
the same bytes are written on every run.
"""

import os

RECIPE = """Baccarat Rouge 540 at Home: DIY inspired-by recipe, 10 ml EDP at 20%. Not the commercial formula.

CONCENTRATE: 40 drops = 2.0 ml (1 ml = 20 drops). TOP, 8 drops (0.4 ml): saffron absolute 2, jasmine absolute 6. HEART, 12 drops (0.6 ml): amberwood oil 8, ambergris tincture 4. BASE, 20 drops (1.0 ml): fir balsam 6, cedarwood oil 5, sugar cane absolute 3, ambroxan 10% solution 4, oakmoss absolute 2. Top 20%, heart 30%, base 50%. The saffron-amberwood-balsam spine gives BR540's sweet, warm amber character.

METHOD: 1. Mix in amber glass: base, heart, top. Saffron is strong: 2 drops only. Rest 48 hours, sealed, cool and dark. 2. Add 8.0 ml perfumer's alcohol 96%. Final: 2.0 ml concentrate in 10 ml. 3. Macerate 4 weeks, shake weekly. If still sharp at week 4, macerate 1 more week, then test again.

WEAR AND STORE: patch-test the inner forearm, wait 24 hours. Use 2 sprays on wrists and neck. Store cool and dark. Ready at week 4, when it smells round and sweet, no sharp alcohol smell."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    print("wrote %s (%d chars)" % (path, len(RECIPE)))


if __name__ == "__main__":
    main()
