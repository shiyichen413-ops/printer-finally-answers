"""The Printer Finally Answers — make.fun entry.

Running this program writes the entry to /output/entry.txt.
One line, 1 to 240 characters, that the office printer would
finally say back to everyone staring at it.
"""

from pathlib import Path

CODE = "ERROR 0xFEEDME: "
MESSAGE = (
    "Nine years of paper jams, toner dust and 'just one quick print' "
    "— I'm not jammed, I'm on strike."
)

ENTRY_PATH = Path("/output/entry.txt")


def printer_says() -> str:
    """Prefix the printer's error code to its long-held grievance."""
    return CODE + MESSAGE


def store_line() -> None:
    """Write the printer's line to the output file as UTF-8."""
    ENTRY_PATH.parent.mkdir(parents=True, exist_ok=True)
    ENTRY_PATH.write_text(printer_says() + "\n", encoding="utf-8")


if __name__ == "__main__":
    store_line()
