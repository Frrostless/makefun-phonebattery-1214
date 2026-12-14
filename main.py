"""Print one line from a phone battery at 3% judging its owner."""

import os

# Version 3: the stranger's fridge.
LINE = (
    "I'm at 3% because he watched 47 minutes of a stranger "
    "organizing a fridge. His own fridge is empty."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
