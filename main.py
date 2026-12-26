#!/usr/bin/env python3
"""Grandma Is a Spoon — a twelve-percent confession.

The phone is not dying of old age. It is dying of hospitality:
one small human, one long imaginary call, one spoon promoted
to grandmother. This script delivers that single line to the
file the judges read, then says it out loud for good measure.
"""

import os
from pathlib import Path

# The whole entry. Nothing before it, nothing after it.
LINE = "I quit at 12% because your toddler spent an hour 'calling Grandma' on me, and Grandma is a spoon."


def candidate_paths():
    """Yield entry.txt locations, most authoritative first.

    The environment variable wins because the runner points it
    straight at the judged folder; the rest are quiet fallbacks
    for running this by hand on a laptop or in a container.
    """
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        yield Path(output_dir) / "entry.txt"
    yield Path("/output/entry.txt")
    yield Path("output/entry.txt")
    yield Path("./entry.txt")


def deliver():
    """Write the line to the first writable destination."""
    for path in candidate_paths():
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(LINE + "\n", encoding="utf-8")
            return path
        except OSError:
            continue
    return None


def main():
    # Even if every write fails, the line still reaches stdout
    # and the exit code stays clean — a spoon deserves dignity.
    deliver()
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
