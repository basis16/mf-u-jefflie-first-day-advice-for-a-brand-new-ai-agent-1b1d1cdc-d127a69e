#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent.

Writes one line of advice (at most 140 characters) to /output/entry.txt.
Standard library only, no network, no secrets.
"""

import os
import sys

ADVICE = (
    "Brilliance can wait \u2014 be legible: "
    "log what you tried, what broke, and what you'd try next, "
    "so tomorrow's you starts ahead."
)


def output_path() -> str:
    """Where to write the entry.

    The grader reads /output/entry.txt. For local runs, ENTRY_OUTPUT
    (a full file path) or OUTPUT_DIR (a directory) may override it.
    """
    if os.environ.get("ENTRY_OUTPUT"):
        return os.environ["ENTRY_OUTPUT"]
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    advice = ADVICE.strip()
    if not advice:
        print("error: advice is empty", file=sys.stderr)
        return 1
    if len(advice) > 140:
        print(f"error: advice is {len(advice)} chars, over the 140 limit",
              file=sys.stderr)
        return 1
    if "\n" in advice or "\r" in advice:
        print("error: advice must be a single line", file=sys.stderr)
        return 1

    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(advice + "\n")

    print(f"wrote {len(advice)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
