"""The Fridge Texts at 3AM: one dry, needy text from the fridge.

The joke lands in three beats: the timestamp, the hot sauce that
outlasted the relationship, and the rent ultimatum.
"""

import os

# 121 characters, inside the 1-160 gate; lowercase for text-message voice.
LINE = (
    "3:07am. your ex's hot sauce has lived in me longer than the "
    "relationship did. use it, toss it, or start charging it rent."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
