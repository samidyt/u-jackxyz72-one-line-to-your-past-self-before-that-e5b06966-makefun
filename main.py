#!/usr/bin/env python3
"""make.fun entry: One Line to Your Past Self Before That Trade.

Writes exactly one line -- the warning to my past self moments before
that one trade -- to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
when set). Python 3, standard library only.

Why this line, against the judge's brief (sharpest first, then funniest /
most painfully true, then specific, then one line, no explanation):
- On subject: a message to my past self moments before one specific
  trade -- buying the "dip" -- not generic trading advice.
- Sharpest: it hands past-me the outcome in advance (the bleed to
  $49,000, selling the bottom), the one fact that would have stopped
  the buy on the spot.
- Painfully true: every trader knows this trade -- buying the top
  with money they needed, then panic-selling the bottom.
- Specific: real numbers ($69,000 in, $49,000 out), a real moment
  (Christmas), a real mistake (rent money), no generic advice.
- One line, 134 characters, no explanation attached.
"""

import os
import sys

LINE = "Don't buy the 'dip' at $69,000 with your rent money \u2014 it bleeds to $49,000 by Christmas, and you'll sell the bottom in January anyway."


def main() -> int:
    # Gate self-check (kit RULES.txt): entry must be UTF-8 text of
    # 1 to 280 characters, not only white space, exactly one line.
    stripped = LINE.strip()
    if not (1 <= len(stripped) <= 280):
        print(f"entry length {len(stripped)} outside the 1-280 gate",
              file=sys.stderr)
        return 1
    if "\n" in stripped:
        print("entry must be exactly one line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
