#!/usr/bin/env python3
"""Write the one-line excuse to entry.txt in the output directory."""

import os
from pathlib import Path

EXCUSE = (
    "My README says 'works on my machine' because only my machine has "
    "answers.db: 214 answers my program looks up instead of computing."
)


def main() -> None:
    if not 1 <= len(EXCUSE) <= 280 or "\n" in EXCUSE:
        raise ValueError("excuse must be one line of 1-280 characters")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # Bytes, not text mode: no trailing newline is ever added.
    (output_dir / "entry.txt").write_bytes(EXCUSE.encode("utf-8"))


if __name__ == "__main__":
    main()
