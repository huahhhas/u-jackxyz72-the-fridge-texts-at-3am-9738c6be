"""The Fridge Texts at 3AM: write the one line the fridge texts its owner."""

import os

LINE = (
    "3am. opening me four times won't spawn new food \u2014 "
    "i'm a fridge, not a loot box, and the leftovers aren't respawning either."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
