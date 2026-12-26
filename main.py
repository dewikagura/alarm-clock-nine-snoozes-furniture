# SPDX-License-Identifier: MIT
"""Alarm-clock excuse note, written by the clock."""
import os

ENTRY = (
    "Please excuse him: I rang at seven, he hit snooze nine times "
    "like we were negotiating, and by round nine I had accepted my "
    "new job as bedside furniture."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
