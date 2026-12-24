"""A Biscuit for the Map: one excuse for being late to work.

Gate: /output/entry.txt, UTF-8, 1-140 characters, one line.
Judge order: a complete late-to-work excuse, a real laugh from
a twist or specific absurd detail, originality, punchiness, and
an everyday workplace setting. Drafts are scored in that order.
The winning scene is small and visual: a toddler has hidden the
shoes and now runs a tiny extortion racket, biscuit for the map.
"""

import os

# (line, excuse, laugh, original, punchy, workplace)
DRAFTS = [
    (
        "Sorry I'm late, boss: the toddler next door hid both "
        "my shoes, then charged me one biscuit for the map.",
        5, 5, 5, 5, 5,
    ),
    (
        "Sorry I'm late: my cat sat on my work shirt and held "
        "it hostage until the tuna ransom cleared.",
        5, 4, 3, 5, 4,
    ),
    (
        "Sorry I'm late, the bus stopped for a family of ducks "
        "and the driver made us applaud the last duckling.",
        5, 4, 4, 4, 3,
    ),
    (
        "Sorry I'm late: I put my keys somewhere safe, and "
        "safe has not returned my calls.",
        5, 3, 3, 5, 3,
    ),
    (
        "Sorry I'm late, boss, my alarm clock and I are in "
        "couples therapy and today was a breakthrough.",
        5, 3, 4, 4, 4,
    ),
]

WEIGHTS = (16, 8, 4, 2, 1)


def chosen_line():
    ranked = sorted(
        DRAFTS,
        key=lambda draft: (
            sum(w * s for w, s in zip(WEIGHTS, draft[1:])),
            -len(draft[0]),
        ),
        reverse=True,
    )
    line = ranked[0][0]
    assert 1 <= len(line) <= 140, len(line)
    assert "\n" not in line
    assert line.startswith("Sorry I'm late"), line
    return line


def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w",
              encoding="utf-8") as handle:
        handle.write(chosen_line())


if __name__ == "__main__":
    main()
