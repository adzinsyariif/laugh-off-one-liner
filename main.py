"""Entry for make.fun bounty "The One-Line Laugh-Off"
(u-kangdanker-the-one-line-laugh-off-2ad8b2c9).

Writes the one-line joke below to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR when set, otherwise /output). The text is embedded
as a constant so the program never depends on the working directory.
v1: tournament champion among seven authored candidates.
v2: final text after head-to-head defence — two later revisions were
judged against this line in both A/B orders and both lost, so the
champion line stands as the final entry.
"""

import os
from pathlib import Path

ENTRY_TEXT = "Adulthood is googling 'is this chicken still good' with the confidence of a surgeon mid-operation."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
