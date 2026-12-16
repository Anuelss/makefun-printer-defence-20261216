"""The Printer's Defence: one first-person excuse from the office printer."""

import os
from pathlib import Path

LINE = (
    "In my defence, I flashed 'low toner' for three weeks — "
    "jamming five minutes before the deadline was the first "
    "meeting request anyone accepted."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_text(LINE, encoding="utf-8")

    # Read it back and hold the line to the brief: one line, 1-200 chars.
    written = entry.read_text(encoding="utf-8")
    assert written == LINE
    assert "\n" not in written
    assert 1 <= len(written) <= 200


if __name__ == "__main__":
    main()
