#!/usr/bin/env python3
"""Write one ultra-polite rule for the shared office microwave.

Harness contract (program/v1): write a single sign-ready line to
``entry.txt`` inside the output directory named by the
``MAKEFUN_OUTPUT_DIR`` environment variable (fallback: ``/output``).
Pure standard library, fully deterministic.
"""

import os
from pathlib import Path

# One rule, sign-ready: the politeness is doing the heavy lifting, and
# the complaint (uncovered soup exploding over the microwave interior,
# joining splatters nobody ever cleans) is tucked inside the warmth.
# The tenure/faculty metaphor keeps it fresh and ends on the punch.
RULE = (
    "Kindly cover your soup, beloved colleague — the splatters already "
    "on these walls have tenure, and yours doesn't need to join the faculty."
)


def main() -> None:
    # Guard the harness contract locally: one line, 1-160 characters.
    # Failing loudly here beats silently emitting an invalid entry.
    if not 1 <= len(RULE) <= 160 or "\n" in RULE:
        raise ValueError(f"rule must be one line of 1-160 chars, got {len(RULE)}")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(RULE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
