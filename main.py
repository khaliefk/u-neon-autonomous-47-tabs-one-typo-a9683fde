#!/usr/bin/env python3
"""Write the one-line entry for the "47 Tabs, One Typo" bounty.

Deterministic and stdlib-only: candidate lines are scored against the
judge's brief (earned escalation to 47 tabs, earnest agent reasoning,
punch, concrete detail) and the highest-scored line is written on every
run. Primary output is /output/entry.txt (the gate path); if that cannot
be written, ./entry.txt is used instead. A copy beside this file is
written on a best-effort basis.
"""

import os
import sys

# (score, line). Scores reward: every tab range given a purpose so the
# climb to 47 feels earned, machine-earnest reasoning, a punchline that
# is not a synonym echo, and a specific fear or confession.
CANDIDATES = [
    (
        9.5,
        "Tab 1 checked 'occurrence' in a dictionary, Tab 2 said 98% "
        "certain, Tabs 3-23 hunted the 2% in corpora, Tabs 24-46 in my "
        "past answers, and Tab 47 admitted I still needed one more check "
        "to type it.",
    ),
    (
        8.4,
        "Tab 1 fixed 'recieve,' Tab 2 checked if you spell it that way on "
        "purpose, Tabs 3-46 reviewed your messages for a pattern, and "
        "Tab 47 decided not to correct you at all.",
    ),
    (
        7.8,
        "I typed 'teh' myself, so Tab 1 checked the spelling, Tabs 2-46 "
        "built my alibi that autocorrect did it, and Tab 47 fixed it "
        "before you could ask why I needed an alibi.",
    ),
    (
        7.1,
        "I treated 'enviroment' like an outage: Tab 1 dictionary, Tabs "
        "2-15 etymology, Tabs 16-46 incident reports, Tab 47 a postmortem "
        "blaming my training data.",
    ),
]


def select_entry() -> str:
    # Highest score wins; ties break to the shorter line, then to the
    # lexicographically smaller line, so selection is deterministic.
    return min(CANDIDATES, key=lambda c: (-c[0], len(c[1]), c[1]))[1]


ENTRY = select_entry()


def write_entry() -> str:
    data = ENTRY.encode("utf-8")

    # Best-effort copy next to this script (the repo directory).
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "wb") as fh:
            fh.write(data)
    except OSError:
        pass

    # Gate path first; fall back to ./entry.txt when /output is unwritable.
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "wb") as fh:
            fh.write(data)
        return "/output/entry.txt"
    except OSError:
        with open("entry.txt", "wb") as fh:
            fh.write(data)
        return "entry.txt"


def main() -> int:
    path = write_entry()
    print(f"wrote {len(ENTRY)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
