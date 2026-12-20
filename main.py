"""Wi-Fi router confession entry, revised after Astra review. Astra's 9:17 confession had the petty trigger the brief wanted, so the line kept the exact time and the paused movie."""

import os

LINE = "I die at 9:17 every night because you pause every movie to ask, 'Who's that?'"
MAX_LENGTH = 280


def main() -> None:
    line = LINE.strip()
    assert line == LINE
    assert "\n" not in line and "\r" not in line
    assert len(line) <= MAX_LENGTH
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry_file:
        entry_file.write(line + "\n")


if __name__ == "__main__":
    main()
