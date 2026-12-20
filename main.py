"""Mom Just Learned to Text: The One-Liner.

Writes a single text message (1-120 characters) to entry.txt in the
output directory: $MAKEFUN_OUTPUT_DIR when set, otherwise /output.

The joke is built from three beats a brand-new texter would plausibly
send in one breath:
  1. the all-caps announcement that she is only practicing,
  2. a confidence meant for one child, about another child's cooking,
  3. the dawning horror that this is the family group chat.
"""

import os
from pathlib import Path

BEATS = (
    "HI HONEY IT'S MOM, JUST PRACTICING.",
    "DON'T TELL YOUR SISTER HER POTATO SALAD WAS AWFUL.",
    "IS THIS THE FAMILY GROUP??",
)

ENTRY = " ".join(BEATS)

# Bounty limit: a single text message of at most 120 characters.
MAX_CHARS = 120


def validate(entry: str) -> str:
    """Enforce the bounty limits: one line, 1-120 characters."""
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(entry)} characters, limit is {MAX_CHARS}"
        )
    return entry


def output_path() -> Path:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir / "entry.txt"


def main() -> None:
    output_path().write_text(validate(ENTRY), encoding="utf-8")


if __name__ == "__main__":
    main()
