"""The Printer Finally Answers — make.fun entry.

Running this program writes the entry to /output/entry.txt.
One line, 1 to 240 characters, that the office printer would
finally say back to everyone staring at it.
"""

from pathlib import Path

RETORT = "ERROR 0xFEEDME: Nine years of paper jams, toner dust and 'just one quick print' — I'm not jammed, I'm on strike."

DEST = Path("/output/entry.txt")


def retort_text() -> str:
    """Return the printer's comeback exactly as written."""
    return RETORT


def commit_to_disk() -> None:
    """Write the printer's line to the output file as UTF-8."""
    DEST.parent.mkdir(parents=True, exist_ok=True)
    DEST.write_text(retort_text() + "\n", encoding="utf-8")


if __name__ == "__main__":
    commit_to_disk()
