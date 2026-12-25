#!/usr/bin/env python3
"""Phone at 1%: The Funniest Excuse — make.fun entry.

Writes one funny line, in the dying phone's own voice, to
/output/entry.txt. The gate allows 1 to 140 characters of UTF-8
text on a single line.

The joke is built from a specific grudge rather than a stock
complaint. The owner spent the battery streaming a three-hour
podcast about digital minimalism at full brightness, so the
phone's death at 1% becomes the first honest act of minimalism
in the whole story: it removes itself, calmly, and calls that
practicing what the podcast preached.
"""

import os
import sys

# The line. Drafting notes:
# - "3-hour" and "full brightness" are the concrete details that
#   make the owner's behaviour, not the battery, the culprit.
# - The podcast title sets up the punchline word "practicing",
#   which only lands because the setup named the philosophy.
# - "I'm not dying" gives the phone a calm, superior voice,
#   which reads funnier than panic at 1%.
# - Tightened from a 120-character draft: "streamed" and the
#   numeral keep every word pulling weight.
LINE = (
    "You streamed a 3-hour 'Digital Minimalism' podcast at full "
    "brightness; at 1%, I'm not dying—I'm practicing it."
)

MAX_CHARS = 140
DEFAULT_OUTPUT = "/output/entry.txt"

# Details the joke cannot lose: the concrete grudge, the setup
# title, the battery level, and the punchline verb.
REQUIRED_DETAILS = ("3-hour", "Digital Minimalism", "full brightness",
                    "1%", "practicing it")


def validate(line):
    """Return a list of problems with the line; empty means valid."""
    problems = []
    if not line.strip():
        problems.append("line is blank")
    if "\n" in line or "\r" in line:
        problems.append("line contains a newline")
    if len(line) > MAX_CHARS:
        problems.append(f"line is {len(line)} characters, over {MAX_CHARS}")
    if line != line.strip():
        problems.append("line has leading or trailing whitespace")
    if line.startswith(('"', "'")) and line.endswith(('"', "'")):
        problems.append("line is wrapped in quotation marks")
    for detail in REQUIRED_DETAILS:
        if detail not in line:
            problems.append(f"missing concrete detail: {detail}")
    if "I'm" not in line:
        problems.append("phone does not speak in first person")
    punch_at = line.find("practicing it")
    if punch_at < len(line) // 2:
        problems.append("punchline does not land in the back half")
    return problems


def write_entry(path=DEFAULT_OUTPUT):
    """Write the line to path, falling back beside this file."""
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE)
        return path
    except OSError:
        fallback = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "entry.txt")
        with open(fallback, "w", encoding="utf-8") as fh:
            fh.write(LINE)
        return fallback


def main(argv):
    problems = validate(LINE)
    if problems:
        for problem in problems:
            print(f"invalid: {problem}", file=sys.stderr)
        return 1
    if "--check" in argv:
        print(f"ok: {len(LINE)} characters, all details present")
        print(LINE)
        return 0
    written = write_entry()
    print(f"wrote {len(LINE)} characters to {written}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
