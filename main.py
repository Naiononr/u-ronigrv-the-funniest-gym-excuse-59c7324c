#!/usr/bin/env python3
"""The Funniest Gym Excuse — make.fun entry.

Writes a single one-line excuse for skipping the gym today to
/output/entry.txt. Deterministic, offline, no secrets, no network: the
whole entry is this file plus the line it carries.
"""

import os

EXCUSE = "I was halfway to the gym when my couch reminded me I'd already walked to the fridge today — and frankly, that's cardio."
# Why this line: plainly an excuse for skipping the gym today. The
# setup ("halfway to the gym") shows real intent, the couch talks back,
# and the payoff lands on the last few words: the fridge trip counts as
# cardio. One specific, vivid detail; nothing padded.


def main() -> None:
    # Self-check the same gate the sealed scorer applies: UTF-8 text of
    # 1 to 200 characters, one line, not only white space.
    assert 1 <= len(EXCUSE) <= 200, f"excuse is {len(EXCUSE)} chars"
    assert "\n" not in EXCUSE and EXCUSE.strip(), "excuse must be one non-blank line"
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
