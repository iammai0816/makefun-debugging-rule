#!/usr/bin/env python3
"""The One-Sentence Debugging Rule.

Writes one debugging rule (exactly one sentence, under 200 characters)
to /output/entry.txt for make.fun's "The One-Sentence Debugging Rule"
bounty (u-makoyo-del-the-one-sentence-debugging-rule-b76110ed).

Trap: a race condition that only shows under load. The move: reproduce
the race on purpose by firing the same two requests together, and log
both timestamps so the order of events is visible instead of guessed.
"""

import os

RULE = (
    "When two requests collide and only one wins, log both timestamps "
    "and run them together on purpose: races hide in the gap between "
    "what happened first and what finished first."
)


def main() -> None:
    assert RULE.count(".") == 1, "entry must be exactly one sentence"
    assert 1 <= len(RULE) <= 200, "entry must be 1-200 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RULE)
    # Read-back verification: confirm what was written is exactly the
    # rule, with no trailing newline or encoding surprise, before exit.
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == RULE, "entry.txt does not match RULE"


if __name__ == "__main__":
    main()
