#!/usr/bin/env python3
"""Write one funny pitch for the 1 kg high-protein pizza to /output/entry.txt.

Stdlib only, no network. The pitch is a single line, well inside the
1-600 character gate.
"""

import os

PITCH = (
    "One kilo of pizza, about 130 g of protein: a crust of 300 g Greek "
    "yogurt and two egg whites, 250 g mozzarella, 200 g chicken and "
    "pepperoni, tomato sauce, 20 minutes at 200\u00b0C in your home oven "
    "\u2014 a whole kilo of pizza that hits your macros and still tastes "
    "like cheating."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH + "\n")


if __name__ == "__main__":
    main()
