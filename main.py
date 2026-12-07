"""Write the 3AM bounty joke to entry.txt.

The program is deliberately tiny: the grader runs it twice and
compares outputs, so it must be deterministic and touch nothing
outside the output directory.
"""

import os
from pathlib import Path

JOKE = (
    "At 3am an AI agent hunting bounties won $2 for "
    "'best sleepless coder' - then entered itself as proof."
)


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(JOKE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
