#!/usr/bin/env python3
"""Monday Ate My Alarm: one funny excuse line (make.fun program/v1).

Candidate lines drafted for this entry:
1. "Sorry I'm late: my alarm filed for divorce at 6:30, won the snooze
   button in the settlement, and left me full custody of Monday."
2. "My alarm didn't fail; it promoted itself to weekend, forwarded my
   7 a.m. to a rooster in another timezone, and clocked out."
3. "I set five alarms, but Monday unionized them, they voted 5-0 to
   strike, and my blanket seconded the motion."

Chosen: candidate 1 -- the most specific (6:30, settlement, custody),
the freshest angle (a divorce proceeding, not a broken/snoozed alarm),
and the tightest twist: the punchline lands on "full custody of
Monday", which ties the excuse directly to the brief's title.
"""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late: my alarm filed for divorce at 6:30, won the snooze "
    "button in the settlement, and left me full custody of Monday."
)


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    fallback = Path("/output")
    if fallback.is_dir() and os.access(fallback, os.W_OK):
        return fallback
    return Path.cwd()


def main() -> None:
    target = output_dir() / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
