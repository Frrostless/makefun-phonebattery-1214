"""Print one line from a phone battery at 3% judging its owner."""

import os

# Version 2: screen time versus steps.
LINE = (
    "His screen time says 9 hours. His steps say 400. I'm at 3% "
    "and somehow I'm the one who needs rest."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
