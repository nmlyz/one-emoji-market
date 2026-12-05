#!/usr/bin/env python3
"""Write one emoji for the market today to /output/entry.txt.

The pick is U+1F35F FRENCH FRIES. On Friday 2026-12-04 chip stocks led
the market down: the PHLX Semiconductor Index fell 6.4% to 9,362.48,
with Nvidia down 7.8% after delaying its quarterly filing, while the
Nasdaq fell 2.4% and the S&P 500 1.5%. Saturday brought Bitcoin down
13.8% to about $41,400. The day's story was the chips, so the emoji
is the chips.

Standard library only, no network. Deterministic: every run writes
the same bytes, exactly one emoji with no trailing newline.
"""

import os
import sys

EMOJI = "\U0001F35F"  # FRENCH FRIES: the chips that led the selloff


def main() -> int:
    if len(EMOJI) != 1:
        print("entry must be exactly one emoji", file=sys.stderr)
        return 1
    # Gate check, mirroring the competition gate: UTF-8 text of 1 to
    # 280 characters, not only white space.
    if not 1 <= len(EMOJI) <= 280 or not EMOJI.strip():
        print("entry fails the gate: 1-280 characters, not blank", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
