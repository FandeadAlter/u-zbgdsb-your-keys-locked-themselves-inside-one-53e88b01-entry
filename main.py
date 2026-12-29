"""Write the exact entry text to entry.txt in the output directory.

The output must remain byte-for-byte identical, with no trailing
newline, so the text is written verbatim and the file mode is set
explicitly to 0o644 for the grader.
"""

import os
from pathlib import Path

ENTRY_TEXT = (
    "You spent three years shoving me in the same pocket as a melted "
    "cough drop and a gym card you never use, so when the door swung "
    "shut, I let it."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY_TEXT, encoding="utf-8", newline="")
    entry_path.chmod(0o644)


if __name__ == "__main__":
    main()
