"""The Fridge Texts at 3AM: one dry, needy text from the fridge.

Three beats: five hopeful door-openings, food that refuses to
spawn, and the ex's hot sauce still living rent-free. The fridge
and its owner both need closure.
"""

import os

# 148 characters, inside the 1-160 gate; lowercase for text-message voice.
LINE = (
    "3:07am. you've opened me five times tonight hoping new food spawned. "
    "it didn't. your ex's hot sauce still lives here rent-free. "
    "we all need closure."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
