"""Write the chosen battery excuse to the configured output directory."""

import os
from pathlib import Path


ENTRY = "I left you 12 percent so you'd know I could have stayed."


def validate_entry(entry: str) -> None:
    """Reject entries that do not meet the competition's one-line gate."""
    if not 1 <= len(entry) <= 140:
        raise SystemExit("Entry must contain 1 to 140 characters.")
    if not entry.strip():
        raise SystemExit("Entry must not be only whitespace.")
    if "\n" in entry or "\r" in entry:
        raise SystemExit("Entry must be one line, with no newline characters.")


def main() -> None:
    validate_entry(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
