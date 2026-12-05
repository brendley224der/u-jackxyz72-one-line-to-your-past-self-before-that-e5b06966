#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade - make.fun entry.

Writes exactly one line (1-280 chars, UTF-8, no trailing newline) to
/output/entry.txt. Pure Python standard library only.
"""

import os

# v2 (revised from v1): sharper and more specific. Dropped the soft "Hey",
# switched to trader vernacular ("ape"), and added a concrete fact that
# kills the trade - the 80% dump before sunrise - because a specific
# number and moment beats a generic "you'll regret this" warning.
# The line now gives past-me a reason to stop, not just an order to stop.
LINE = (
    "Past me, it's 3 a.m. and you're about to ape your whole paycheck into "
    "that dog coin because a screenshot promised 100x - close the tab: "
    "you're not early, you're the exit liquidity, and it dumps 80% before "
    "sunrise."
)


def main() -> None:
    text = LINE
    assert "\n" not in text, "entry must be exactly one line"
    assert text == text.strip(), "entry must not have leading/trailing whitespace"
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
