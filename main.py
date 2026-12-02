#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake - entry writer (stdlib only).

Writes the recipe text to /output/entry.txt (or $ENTRY_OUT for local tests).
"""
import os

RECIPE = """ONE-POUND BANANA CAKE - brown butter & walnuts

Heat oven to 175C (350F). Grease and flour a 23 cm loaf pan.

1 lb (454 g) very ripe bananas, mashed; 1 lb (454 g) flour; 1 lb (454 g) butter, browned; 1 lb (454 g) sugar; 1 lb (454 g) eggs (about 8); 1 tsp baking soda; 1 tsp vanilla; 1/2 tsp salt; 100 g toasted walnuts, chopped.

Beat butter and sugar 3 min until pale. Add eggs one at a time, then vanilla and bananas. Fold in flour, soda, salt, then walnuts, just until no dry streaks. Bake 55-65 min until a skewer comes out clean and the top springs back. Cool 15 min in the pan, then on a rack.

VARIATIONS: 1) Add 150 g dark choc chips + 1 tsp instant espresso for a mocha crumb. 2) Scatter 3 tbsp palm sugar on top before baking for a crackly crust.

TIPS: Moist crumb: black-spotted bananas; never overmix after the flour. Even rise: fully preheat; do not open the door for 40 min. Big banana flavour: mash the bananas, rest 10 min so their sugars deepen."""

def main():
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    os.chmod(out, 0o644)
    print("wrote %s (%d chars)" % (out, len(RECIPE)))

if __name__ == "__main__":
    main()
