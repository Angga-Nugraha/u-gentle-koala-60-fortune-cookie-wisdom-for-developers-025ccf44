#!/usr/bin/env python3
"""Fortune Cookie Wisdom for Developers.

Writes one original fortune-cookie line for a software developer to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Standard library only: the grader image has no third-party packages.
"""

import os

TEXT = "The legacy code you curse was once a tired engineer's best idea; be gentle, and it will spare your weekend."


def main():
    # Self-check the competition gate before writing: entry.txt must be
    # UTF-8 text of 1 to 120 characters, not only white space.
    if not 1 <= len(TEXT) <= 120:
        raise SystemExit("gate failed: text is %d characters, must be 1-120" % len(TEXT))
    if not TEXT.strip():
        raise SystemExit("gate failed: text is only white space")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == TEXT, "round-trip mismatch"
    print("Wrote %d characters to %s (gate: valid)" % (len(TEXT), path))


if __name__ == "__main__":
    main()
