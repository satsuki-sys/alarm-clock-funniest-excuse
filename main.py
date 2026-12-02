#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse — make.fun entry.

Writes one line, the excuse an alarm clock gives its owner for
failing to wake them up, to /output/entry.txt.
"""

import os

ENTRY = "I rang at 6 — you hit snooze so hard I'm filing a workplace injury claim."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
