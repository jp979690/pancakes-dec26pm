#!/usr/bin/env python3
"""One-Line Recipe for the Perfect Pancakes

Lumpy batter, ten-minute rest, flip on the bubbles.
"""
import os

TEXT = 'Whisk 250 g flour, 2 tsp baking powder, 1 tbsp sugar, salt; stir in 300 ml milk, 1 egg, 30 g melted butter until just lumpy, rest 10 min, fry on medium till bubbles pop, flip once.'
assert len(TEXT) + 1 <= 200


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as h:
        h.write(TEXT + "\n")


if __name__ == "__main__":
    main()

# Revision 2026-12-26 afternoon: re-ran locally, output verified.
