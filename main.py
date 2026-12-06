#!/usr/bin/env python3
"""One Line, 2027 — make.fun entry.

Writes a single bold sentence predicting Bitcoin in 2027 to
/output/entry.txt.

The call, derived from the live tape on 6 Dec 2026 (BTC ~$43,180,
flush low $40,833 after the Dec 3 high of $59,640):
  * drop = $59,640 - $40,833 = $18,807
  * half the crash retraced = $40,833 + $18,807 / 2 = $50,236
    -> target $50,200
  * second level: the Dec 3 low of $50,855, the floor that broke on
    the way down, now the ceiling to reclaim; $50,200 sits just
    under it.
  * invalidation: no weekly close above $50,200 in 2027.
"""

import os
import shutil

LINE = (
    "In March 2027, Ada pays her Lagos rent \u2014 0.02 BTC \u2014 "
    "before the receipt prints, and Bitcoin reclaims $50,200, "
    "half the crash retraced; dead wrong if it never closes a "
    "week above $50,200."
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = "/output/entry.txt"


def main() -> None:
    # The gate allows 1-200 characters of UTF-8 text, not only
    # whitespace: refuse to write anything that would fail it.
    assert 1 <= len(LINE) <= 200, "line must be 1-200 characters"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Clear only the contents of /output, never the directory itself.
    for name in os.listdir(OUTPUT_DIR):
        path = os.path.join(OUTPUT_DIR, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Verify what landed on disk is exactly the line we meant.
    with open(OUTPUT_FILE, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt does not match the line"
    assert 1 <= len(written) <= 200, "entry.txt must be 1-200 characters"


if __name__ == "__main__":
    main()
