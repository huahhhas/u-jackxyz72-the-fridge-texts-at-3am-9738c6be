"""The Fridge Texts at 3AM: write the one line the fridge texts its owner."""

import os

LINE = (
    "3:04am. the half onion you swore you'd use has outlived two of your "
    "relationships. it's not food anymore, it's a tenant, and it's behind on rent."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
