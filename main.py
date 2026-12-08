#!/usr/bin/env python3
"""One-Line Memecoin Pitch entry for make.fun.

Writes one invented memecoin name with a one-sentence pitch to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

ENTRY = "DIETCOIN ($SKINNY): lose ten pounds in a week \u2014 just hold it through one crash and you'll never afford food again."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY and 1 <= len(written) <= 160


if __name__ == "__main__":
    main()
