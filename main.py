#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting (make.fun).

Writes a single one-line excuse to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when set). The output is a constant,
so repeated runs are byte-identical.
"""

import os

LINE = "Sorry, my meeting with the plumber ran over. The plumber is me."


def main() -> None:
    # Gate check, mirroring the sealed scorer: 1-140 UTF-8 chars,
    # not only white space.
    assert 1 <= len(LINE) <= 140, "line fails the 1-140 character gate"
    assert LINE.strip(), "line must not be only white space"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back and confirm the exact bytes were written.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt content mismatch"
    print(f"Wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
