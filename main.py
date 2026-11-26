"""The Printer Finally Answers — make.fun entry.

Running this program writes the entry to /output/entry.txt.
One line, 1 to 240 characters, that the office printer would
finally say back to everyone staring at it.
"""

from pathlib import Path

HEADER = "ERROR 0xFEEDME: "
BODY = "Nine years of paper jams, toner dust and 'just one quick print' — I'm not jammed, I'm on strike."

OUT = Path("/output/entry.txt")


def composed_line() -> str:
    """Put the error-code header in front of the printer's grievance."""
    return HEADER + BODY


def publish_line() -> None:
    """Write the composed line to the output file as UTF-8."""
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(composed_line() + "\n", encoding="utf-8")


if __name__ == "__main__":
    publish_line()
