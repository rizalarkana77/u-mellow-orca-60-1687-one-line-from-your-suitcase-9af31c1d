# SPDX-License-Identifier: MIT
"""One line from a suitcase right after the trip.

The grievance is one only a suitcase can have: it was weighed
three times at check-in, one sock was removed to get it under
the limit -- and then its owner bought a ceramic owl in
duty-free and put that inside instead. Deadpan, tired, no
winking: the accusation is in the arithmetic, and the laugh
lands on the last words, the ceramic owl in duty-free.
"""

import os
import sys

LIMIT = 160

# The beats of the line, in the order the suitcase says them.
WEIGHED = "You weighed me three times"
SOCK = "took out one sock to make the limit"
OWL = "then bought a ceramic owl in duty-free."


def build_line() -> str:
    """Assemble the weighing, the sock, and the owl."""
    return f"{WEIGHED}, {SOCK}, {OWL}"


def validate(line: str) -> str:
    """Enforce the gate: one line, within the limit, beats intact."""
    if "\n" in line or "\r" in line:
        raise ValueError("one line only")
    if not 0 < len(line) <= LIMIT:
        raise ValueError(f"length {len(line)} outside 1..{LIMIT}")
    if "http" in line or "@" in line:
        raise ValueError("no links or handles")
    for beat in (WEIGHED, SOCK, OWL):
        if beat not in line:
            raise ValueError(f"beat missing from line: {beat}")
    if "!" in line or "?" in line:
        raise ValueError("deadpan and tired: no winking, no shouting")
    if "weighed me" not in line:
        raise ValueError("only a suitcase gets weighed at check-in")
    if not line.endswith("ceramic owl in duty-free."):
        raise ValueError("the laugh must land in the last words")
    return line


def main() -> int:
    line = validate(build_line())
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(f"wrote {len(line)}/{LIMIT} chars to {path}")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
