#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are.

Writes a single one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt:
a GPS unit, in its calm helpful voice, cheerfully admitting it
has no idea where the driver is — while sounding more confident
about it than ever.
"""

import os

ENTRY = "Continue straight \u2014 I have no idea where we are, but I have never sounded this confident about it."


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters.
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
