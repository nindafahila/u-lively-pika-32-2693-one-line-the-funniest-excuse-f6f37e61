#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late to Work -- make.fun entry.

The whole entry is one excuse, written to /output/entry.txt. The task
asks for at most 160 characters; the kit gate accepts UTF-8 text of
1 to 500 characters, not only white space. The judge compares excuses
two at a time and keeps the one that lands hardest.

The line: a robot vacuum gets trapped under the couch and cries for
help, and abandoning it feels bad for the speaker's performance
review. The setup is a specific, visual, modern annoyance; the punch
promotes the Roomba to coworker and drags office-review anxiety into
a rescue mission, which is ridiculous yet sayable to a boss with a
straight face. No alarm clock, no traffic, no dog -- the tired
excuses are avoided, and the joke lands on the speaker, not a person.

The program is deterministic: no network, no randomness, no clock, so
both grader runs write identical bytes. Python 3.13, standard library
only. Outside the grader's sandbox, MAKEFUN_OUTPUT_DIR stands in for
/output:

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry I'm late — my Roomba trapped itself under the couch and "
    "cried for help; abandoning a coworker felt bad for my "
    "performance review."
)


def main() -> None:
    # Task limit 160 characters; kit gate: 1 to 500, not only space.
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only white space"
    os.umask(0o022)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_dir.chmod(0o755)
    entry_file = out_dir / "entry.txt"
    entry_file.write_text(ENTRY, encoding="utf-8")
    entry_file.chmod(0o644)


if __name__ == "__main__":
    main()
