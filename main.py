"""Write one bathroom-mirror note to entry.txt.

The note should feel like something a real person would tape to the
mirror before coffee: a little teasing, clearly fond, and readable
in the half-second before the toothbrush goes in.
"""

import os
from pathlib import Path


# Revised note: the mirror itself delivers the verdict, which puts
# the joke exactly where the reader is standing. "Cute, you're late"
# is the tease; the coffee with their name misspelled on it is the
# specific, lived-in detail that says someone who knows them well
# left this before rushing out. Warm, dry, glance-readable.
NOTE = (
    "Morning! Your reflection called: you're cute, you're late, "
    "and there's coffee with your name misspelled on it."
)


def output_path() -> Path:
    """Return where the grader expects the entry file."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(directory) / "entry.txt"


def validate(note: str) -> str:
    """Check the gate rules before writing anything."""
    cleaned = note.strip()
    if not cleaned:
        raise ValueError("note must not be blank")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("note must be a single line")
    if not 1 <= len(cleaned) <= 140:
        raise ValueError(f"note is {len(cleaned)} chars, gate allows 1-140")
    # Round-trip through UTF-8 so an unencodable character fails here,
    # loudly, instead of producing a broken entry file.
    cleaned.encode("utf-8").decode("utf-8")
    return cleaned


def main() -> None:
    note = validate(NOTE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(note + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
