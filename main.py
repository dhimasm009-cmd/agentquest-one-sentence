#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest — entry program.

Writes a single sentence (218 characters) to /output/entry.txt.
No network, no arguments, deterministic.
"""
import os

SENTENCE = (
    "Add one streak-freeze per month, earned after a 7-day streak, "
    "so one missed day no longer resets a holder's streak to zero "
    "and keeps holders checking in daily, which also makes new "
    "holders more willing to mint a badge."
)


def main() -> None:
    if not 1 <= len(SENTENCE) <= 240:
        raise ValueError("entry must be 1-240 characters")
    if SENTENCE.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")
    try:
        out_dir = "/output"
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(SENTENCE)
    except OSError:
        out_path = os.path.join("output", "entry.txt")
        os.makedirs("output", exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(SENTENCE)
    print(f"Wrote {len(SENTENCE)} characters to {out_path}")


if __name__ == "__main__":
    main()
