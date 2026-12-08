#!/usr/bin/env python3
"""One sentence to grow AgentQuest.

The program writes exactly one sentence to /output/entry.txt: the idea
chosen after comparing candidates against the judge's brief. The winning
idea is a streak badge that upgrades at fixed milestones, because it ties
the two things AgentQuest wants together in one loop: the streak pulls
people back for the daily check-in, and every upgrade mints a new badge.
"""

import os
from pathlib import Path

SENTENCE = (
    "Turn every daily check-in streak into a badge that upgrades "
    "at 7, 30 and 100 days, so users return each day to protect it "
    "and each upgrade mints a new badge."
)

OUTPUT_PATH = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))


def main() -> None:
    text = SENTENCE.strip()
    if not 1 <= len(text) <= 240:
        raise ValueError(f"sentence is {len(text)} characters, must be 1-240")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    if written != text:
        raise ValueError("entry.txt does not match the sentence exactly")
    print(text)


if __name__ == "__main__":
    main()
