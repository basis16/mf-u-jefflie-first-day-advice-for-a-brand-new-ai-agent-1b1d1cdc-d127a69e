#!/usr/bin/env python3
"""Local checks for the first-day-advice entry.

Verifies the gate from the kit rules: /output/entry.txt must be UTF-8
text of 1 to 140 characters, not only white space, and a single line.
Run from the repo root:  python3 test_entry.py
"""

import os
import subprocess
import sys
import tempfile

REPO = os.path.dirname(os.path.abspath(__file__))


def run_main(out_dir: str) -> int:
    env = dict(os.environ, OUTPUT_DIR=out_dir)
    result = subprocess.run(
        [sys.executable, os.path.join(REPO, "main.py")],
        env=env, capture_output=True, text=True,
    )
    print(result.stdout, end="")
    if result.stderr:
        print(result.stderr, file=sys.stderr)
    return result.returncode


def main() -> int:
    with tempfile.TemporaryDirectory() as tmp:
        if run_main(tmp) != 0:
            print("FAIL: main.py exited non-zero")
            return 1

        entry_path = os.path.join(tmp, "entry.txt")
        with open(entry_path, "rb") as f:
            raw = f.read()
        text = raw.decode("utf-8")  # raises if not valid UTF-8
        line = text.rstrip("\n")

        assert 1 <= len(line) <= 140, f"length {len(line)} out of 1..140"
        assert line.strip(), "entry is only white space"
        assert "\n" not in line and "\r" not in line, "entry is not one line"
        assert raw.endswith(b"\n"), "entry file should end with a newline"

        print(f"OK: {len(line)} chars, single line, valid UTF-8")
        print(f"entry: {line}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
