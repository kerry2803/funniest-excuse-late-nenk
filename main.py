#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late."""
from pathlib import Path

ENTRY = (
    "A goose union picketed my driveway at 8:05, and crossing meant "
    "honking at labour I respect more than punctuality."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        out = Path(__file__).with_name("entry.txt")
        out.write_text(ENTRY + "\n", encoding="utf-8")
    # Read-back guard: the file on disk must be exactly the entry line.
    assert out.read_text(encoding="utf-8") == ENTRY + "\n"
    assert "\n" not in ENTRY


if __name__ == "__main__":
    main()
