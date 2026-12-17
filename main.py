"""Write one funny excuse for being late to work.

The joke is built from a relatable setup (setting several alarms as a
safety net) and a workplace-flavoured twist: the alarms organise
collectively and bargain for a later start, leaving their owner out of
the negotiation entirely.
"""

import os

# Setup: three alarms, the classic over-insurance against oversleeping.
SETUP = "Sorry I'm late \u2014 my three alarms unionized overnight"
# Punchline: they won themselves (and, by omission, not me) a later start.
PUNCHLINE = "and negotiated a later start without me."

LINE = f"{SETUP} {PUNCHLINE}"


def build_line() -> str:
    """Return the single excuse line, stripped of stray whitespace."""
    return " ".join(LINE.split())


def check_gate(line: str) -> None:
    """Enforce the competition gate before anything is written."""
    if not 1 <= len(line) <= 140:
        raise ValueError(f"line must be 1-140 characters, got {len(line)}")
    if not line.strip():
        raise ValueError("line must not be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")


def main() -> None:
    line = build_line()
    check_gate(line)
    # The grader reads /output/entry.txt; OUTPUT_PATH only exists so the
    # same program can be validated locally without touching /output.
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
