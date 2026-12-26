#!/usr/bin/env python3
"""Two Drops Left: a museum-label note for the shared coffee machine.

Writes one passive-aggressive line (at most 180 characters) to
/output/entry.txt.
"""
import pathlib

NOTE = (
    "NOW ON VIEW: 'Almost Coffee' — two drops, generously donated by "
    "whoever drank the rest. Please don't brew; the exhibit must remain untouched."
)
DEST = pathlib.Path("/output/entry.txt")


def main() -> None:
    if not 1 <= len(NOTE) <= 180:
        raise ValueError(f"note must be 1-180 characters, got {len(NOTE)}")
    if "\n" in NOTE or not NOTE.strip():
        raise ValueError("note must be one non-empty line")
    DEST.parent.mkdir(parents=True, exist_ok=True)
    DEST.write_text(NOTE, encoding="utf-8")


if __name__ == "__main__":
    main()
