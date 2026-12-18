"""Print one deadpan status line and save it to /output/entry.txt."""

import os

LINE = (
    "Day three of the five-minute task: it has started asking me for "
    "status updates, so I told it 'five more minutes' and we both "
    "pretended to believe me."
)


def main() -> None:
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
