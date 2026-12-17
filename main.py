#!/usr/bin/env python3
"""Cron confessions: one excuse, at most 140 characters.

Running this file writes that single line to /output/entry.txt,
unless --output points somewhere else.
"""

import argparse
import os
import sys
from pathlib import Path

# The whole entry. Five stars looked tidy; monthly would have
# needed actual knowledge of which field means what.
LINE = (
    "I set it to every minute so we'd catch bugs early; monthly "
    "was the plan, but I typed five stars and called it confidence."
)
LIMIT = 140
FALLBACK_PATH = "/output/entry.txt"


def check(line: str) -> str | None:
    """Return a complaint about the line, or None if it passes."""
    if not line.strip():
        return "the entry is empty"
    if line != line.strip():
        return "the entry has stray space at an end"
    if any(mark in line for mark in ("\n", "\r", "\t")):
        return "the entry must stay on one line"
    if "  " in line:
        return "the entry contains a double space"
    if line[-1] not in ".!?":
        return "the entry should end like a finished sentence"
    if len(line) > LIMIT:
        return f"the entry runs {len(line)} characters, over the {LIMIT} limit"
    return None


def emit(destination: Path, line: str) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line + "\n", encoding="utf-8")
    os.chmod(destination, 0o644)


def run(argv: list[str] | None = None) -> int:
    options = argparse.ArgumentParser(
        description="Write the cron-confession line to a text file."
    )
    options.add_argument(
        "--output",
        default=FALLBACK_PATH,
        help="where to write (default: %(default)s)",
    )
    parsed = options.parse_args(argv)

    complaint = check(LINE)
    if complaint is not None:
        print(f"refusing to write: {complaint}", file=sys.stderr)
        return 1

    target = Path(parsed.output)
    try:
        emit(target, LINE)
    except OSError as err:
        print(f"could not write {target}: {err}", file=sys.stderr)
        return 1

    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
