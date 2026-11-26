"""The Printer Finally Answers — make.fun entry.

Running this program writes the entry to /output/entry.txt.
One line, 1 to 240 characters, that the office printer would
finally say back to everyone staring at it.
"""

from pathlib import Path

ENTRY_TEXT = (
    "ERROR 0xFEEDME: Nine years of paper jams, toner dust and "
    "'just one quick print' — I'm not jammed, I'm on strike."
)

OUTPUT_PATH = Path("/output/entry.txt")


def write_entry() -> None:
    """Write the printer's line to the output file as UTF-8."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    write_entry()
