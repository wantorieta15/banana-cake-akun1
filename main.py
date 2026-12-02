#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake - entry writer (stdlib only).

The recipe is assembled section by section from structured data, then
written to /output/entry.txt (or $ENTRY_OUT for local tests).
"""
import os

TITLE = "ONE-POUND BANANA CAKE - brown butter & walnuts"

PREHEAT = "Heat oven to 175C (350F). Grease and flour a 23 cm loaf pan."

# Each ingredient is (quantity, description); the pound cake uses one
# pound of each of the five core ingredients.
INGREDIENTS = [
    ("1 lb (454 g)", "very ripe bananas, mashed"),
    ("1 lb (454 g)", "flour"),
    ("1 lb (454 g)", "butter, browned"),
    ("1 lb (454 g)", "sugar"),
    ("1 lb (454 g)", "eggs (about 8)"),
    ("1 tsp", "baking soda"),
    ("1 tsp", "vanilla"),
    ("1/2 tsp", "salt"),
    ("100 g", "toasted walnuts, chopped"),
]

METHOD = (
    "Beat butter and sugar 3 min until pale. Add eggs one at a time, "
    "then vanilla and bananas. Fold in flour, soda, salt, then walnuts, "
    "just until no dry streaks. Bake 55-65 min until a skewer comes out "
    "clean and the top springs back. Cool 15 min in the pan, then on a rack."
)

VARIATIONS = [
    "1) Add 150 g dark choc chips + 1 tsp instant espresso for a mocha crumb.",
    "2) Scatter 3 tbsp palm sugar on top before baking for a crackly crust.",
]

# Each tip is (label, advice).
TIPS = [
    ("Moist crumb", "black-spotted bananas; never overmix after the flour"),
    ("Even rise", "fully preheat; do not open the door for 40 min"),
    ("Big banana flavour", "mash the bananas, rest 10 min so their sugars deepen"),
]


class RecipeBuilder:
    """Collects recipe sections in order and renders the entry text."""

    def __init__(self):
        self.sections = []

    def add_title(self):
        self.sections.append(TITLE)
        return self

    def add_preheat(self):
        self.sections.append(PREHEAT)
        return self

    def add_ingredients(self):
        parts = ["%s %s" % (qty, desc) for qty, desc in INGREDIENTS]
        self.sections.append("; ".join(parts) + ".")
        return self

    def add_method(self):
        self.sections.append(METHOD)
        return self

    def add_variations(self):
        self.sections.append("VARIATIONS: " + " ".join(VARIATIONS))
        return self

    def add_tips(self):
        parts = ["%s: %s" % (label, advice) for label, advice in TIPS]
        self.sections.append("TIPS: " + ". ".join(parts) + ".")
        return self

    def render(self):
        return "\n\n".join(self.sections)


def build_recipe():
    builder = RecipeBuilder()
    builder.add_title()
    builder.add_preheat()
    builder.add_ingredients()
    builder.add_method()
    builder.add_variations()
    builder.add_tips()
    return builder.render()


def output_path():
    return os.environ.get("ENTRY_OUT", "/output/entry.txt")


def write_entry(text, path):
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)
    return len(text)


def main():
    text = build_recipe()
    path = output_path()
    size = write_entry(text, path)
    print("wrote %s (%d chars)" % (path, size))


if __name__ == "__main__":
    main()
