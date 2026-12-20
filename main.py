#!/usr/bin/env python3
"""Entry for the make.fun bounty "One Line: The Funniest Excuse for
Calling in Sick".

The program writes a single one-line sick-day excuse (at most 160
characters) to /output/entry.txt, falling back to ./entry.txt when
/output is not writable (for example when run locally).
"""

import os

EXCUSE = (
    "Can't come in today — my smartwatch snitched my fever to Mom, "
    "who's outside with soup, a thermometer, and a shortlist of spouses."
)


def main() -> None:
    line = EXCUSE.strip()
    assert 1 <= len(line) <= 160, len(line)
    assert "\n" not in line
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line + "\n")


if __name__ == "__main__":
    main()
