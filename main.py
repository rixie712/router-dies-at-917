"""Wi-Fi router confession entry, revised after Astra review.

Astra's 9:17 confession had the petty trigger the brief wanted, so the line kept the exact time and the paused movie, and dropped the quotation marks for a cleaner read.
"""

import os

LINE = "I die at 9:17 every night because you pause every movie to ask, 'Who's that?'"


def main() -> None:
    # Guard: collapse stray whitespace so the confession stays one line.
    line = " ".join(LINE.strip().split())
    assert "\n" not in line and 1 <= len(line) <= 280, f"line length {len(line)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
