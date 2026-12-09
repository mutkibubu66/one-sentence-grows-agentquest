#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest — make.fun entry.

Writes the single growth-idea sentence for the 'One Sentence to Grow
AgentQuest' bounty to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt) and to stdout. Stdlib only, deterministic: same bytes
on every run.
"""

import os
import sys

LINE = (
    "Give every badge a streak flame that brightens with each consecutive "
    "daily check-in and dies when a day is missed, so holders return daily "
    "to keep their badge burning and mint new badges to light fresh flames."
)

# Idea this line carries: a visible streak flame on each badge turns the
# daily check-in into something holders can see and lose — the flame
# dying on a missed day is the loss-aversion hook that brings them back
# tomorrow, and a fresh badge is the reason to mint another one. Revised
# pass: "dims" -> "dies" and "glowing" -> "burning" to make the loss
# sharper and the daily-return loop explicit.


def main() -> int:
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE == LINE.strip(), "entry must not start or end with whitespace"
    assert len(LINE) <= 240, f"entry is {len(LINE)} chars, over the 240 limit"
    print(f"entry: {len(LINE)} chars (limit 240)", file=sys.stderr)
    data = (LINE + "\n").encode("utf-8")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)

    sys.stdout.buffer.write(data)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
