"""Write the exact entry text to entry.txt in the output directory.

Competition: Let the Door Swing Shut
(slug u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01).

The output must remain byte-for-byte identical (143 bytes, UTF-8,
with no trailing newline), so the text is written verbatim and the
file mode is set explicitly to 0o644 for the grader. OUTPUT_DIR
selects the destination directory and defaults to /output.

Voice note: the keys are not dramatic villains, just tired and petty
after three years beside a melted cough drop and an unused gym card.
That small, concrete neglect is the motive, and the last clause is
the punchline: locking the door was a choice, not an accident. Any
edit that softens the details or adds a trailing newline would blunt
that timing, so the wording below is treated as frozen.
"""

import os
from pathlib import Path

ENTRY_TEXT = (
    "You spent three years shoving me in the same pocket as a melted "
    "cough drop and a gym card you never use, so when the door swung "
    "shut, I let it."
)

# The grader looks for this exact filename inside OUTPUT_DIR, so it
# lives in one constant instead of being repeated as a bare string.
OUTPUT_FILENAME = "entry.txt"

# Self-check: guard against accidental edits to the exact entry text.
EXPECTED_BYTE_LENGTH = 143
assert len(ENTRY_TEXT.encode("utf-8")) == EXPECTED_BYTE_LENGTH
assert not ENTRY_TEXT.endswith("\n")


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / OUTPUT_FILENAME
    entry_path.write_text(ENTRY_TEXT, encoding="utf-8", newline="")
    entry_path.chmod(0o644)


if __name__ == "__main__":
    main()
