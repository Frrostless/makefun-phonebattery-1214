"""Print one line from a phone battery at 3% judging its owner."""

import os

# Version 1 (champion): driveway video over mother.
LINE = (
    "Three percent left, and he's spending it on a video of a man "
    "pressure-washing a driveway. His mother called twice."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
