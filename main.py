#!/usr/bin/env python3
"""Write one short iced matcha latte recipe (in grams) to /output/entry.txt."""

import os

RECIPE = """Perfect Iced Matcha Latte
Sift 4 g ceremonial matcha into a bowl. Add 15 g water at 75°C, whisk to a paste; add 45 g more 75°C water, whisk in a W for 20 seconds until foamy and lump-free.
Stir 12 g honey sweetener into 180 g cold milk. Fill a glass with 90 g ice, add the sweet milk, then pour matcha slowly over a spoon's back so it layers on top. Stir to drink.
Tip: 75°C water, never boiling, keeps matcha sweet not bitter; 4 g matcha to 240 g liquid stays vivid, not milky."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # Write atomically so a partial file is never left behind.
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    os.replace(tmp_path, "/output/entry.txt")


if __name__ == "__main__":
    main()
