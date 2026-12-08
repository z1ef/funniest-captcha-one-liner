#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — make.fun entry.

Writes a single line, spoken in the CAPTCHA's own voice, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output). Deterministic:
the same bytes on every run, no network, stdlib only.
"""

import os
import stat

LINE = (
    "Prove you're human: click every traffic light. "
    "We already know the answer \u2014 we just enjoy watching "
    "you audition for your own species."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    assert 1 <= len(LINE) <= 200, "line must be 1-200 characters"
    assert LINE.strip() == LINE, "no leading/trailing whitespace"
    with open(path, "wb") as fh:
        fh.write(data)
    # Only the file's own mode is set; the output directory itself
    # is never chmodded, so this stays safe on read-only filesystems.
    os.chmod(path, 0o644)
    # Read it back and confirm the round trip is byte-identical,
    # so a partial write can never slip through silently.
    with open(path, "rb") as fh:
        assert fh.read() == data, "entry.txt round trip mismatch"


if __name__ == "__main__":
    main()
