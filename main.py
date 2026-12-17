"""Save the Burnt Rice: a three-step kitchen rescue.

Writes exactly three short steps in English to /output/entry.txt.
Python 3.13, standard library only, no network access.
"""

import os
import sys

ENTRY = (
    "1. Take the pot off the heat, lid on, and rest 5 minutes \u2014 never stir. "
    "2. Spoon only the pale top rice into a clean bowl, stopping at the first "
    "browned grain. "
    "3. Lay white bread on top, lid on, 10 minutes to draw out the smell, "
    "then lift the bread and fluff with a fork."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> None:
    """Gate mirror: 1-280 chars, not whitespace-only, exactly three steps."""
    if not text or text != text.strip():
        raise SystemExit("entry must not be empty or padded with whitespace")
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"entry length {len(text)} outside 1-280")
    markers = ["1.", "2.", "3."]
    positions = [text.find(marker) for marker in markers]
    if any(position < 0 for position in positions):
        raise SystemExit("entry must contain steps 1, 2 and 3")
    if positions != sorted(positions):
        raise SystemExit("steps must appear in order 1, 2, 3")
    if text.count("1.") + text.count("2.") + text.count("3.") != 3:
        raise SystemExit("entry must contain exactly three steps")


def main() -> int:
    text = ENTRY.strip()
    validate(text)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
