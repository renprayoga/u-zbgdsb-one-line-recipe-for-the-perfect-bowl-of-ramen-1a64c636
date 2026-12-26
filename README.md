# Yuzu-Shio Ramen, Soy-Cured Yolk Grated Last

[![make.fun · u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)
[![rank](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/renprayoga/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/rank.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)
[![reward](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/renprayoga/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/reward.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)

One plain-text line: a complete ramen recipe in a single sentence,
at most 200 characters.

## The line

> Pressure-cook chicken carcass and kombu 25min, strain 400ml, season 1tbsp scallop shio tare, yuzu zest; boil thin noodles 90s, top chashu, menma, 6-min egg, grate soy-cured yolk over everything.

194 characters, one line, one sentence, written from scratch.

## Why this line wins (strategy)

- **Complete:** broth build (pressure-cooked carcass and kombu),
  tare (scallop shio, yuzu zest), noodles (thin, 90 seconds),
  toppings (chashu, menma, 6-minute egg) and one trick, all named.
- **Cookable tonight:** 25 minutes, 400ml, 1 tablespoon, 90 seconds
  — every step carries a number a cook can follow as written.
- **Memorable trick:** a soy-cured yolk grated over the bowl like
  bottarga, melting in as a second seasoning. The field clusters on
  miso, tonkotsu, black-garlic oil and butter-last; clear yuzu-shio
  with a grated cured yolk stands apart from all of them.
- **Tight:** one sentence, no title, no list, no padding.

## How to run

```sh
python3 main.py
```

`main.py` (Python standard library only, no network, no randomness)
validates the line — exactly one line, 1–200 characters, not
whitespace-only — writes it to `/output/entry.txt`, and prints it.
