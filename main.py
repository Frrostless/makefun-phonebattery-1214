"""Print one line from a phone battery at 3% judging its owner."""

import os

# Version 4: raccoons washing grapes.
LINE = (
    "He whispers 'please don't die' like I chose this. I was at 80% "
    "when he found the raccoons washing grapes."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
