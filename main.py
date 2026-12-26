#!/usr/bin/env python3
"""One-line ramen recipe entry (make.fun judged-artifact, program/v1).

Strategy, from the judge's criteria in order:
1. Complete: broth build, noodles, tare/seasoning, toppings and one
   memorable trick all named in a single sentence.
2. Cookable tonight: pressure-cooker time, broth volume, tare amount
   and a 90-second noodle boil are concrete numbers, not slogans.
3. Memorable trick: a soy-cured egg yolk grated over the bowl like
   bottarga -- specific, surprising, and it seasons as it melts.
   The field's titles cluster on miso, tonkotsu, black-garlic oil,
   butter-last and warm-the-bowl, so this goes clear yuzu-shio.
4. One sentence, one line, no title, well under the 200-char gate.
"""

import os

LINE = (
    "Pressure-cook chicken carcass and kombu 25min, strain 400ml, "
    "season 1tbsp scallop shio tare, yuzu zest; boil thin noodles 90s, "
    "top chashu, menma, 6-min egg, grate soy-cured yolk over everything."
)


def main() -> None:
    assert LINE.strip(), "line must not be whitespace-only"
    assert "\n" not in LINE, "line must be a single line"
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, gate is 1-200"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
