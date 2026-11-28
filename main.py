"""The Printer Finally Answers: one line, the printer's comeback.

Writes the winning line to /output/entry.txt (or $ENTRY_OUTPUT_DIR/entry.txt
for local testing). The text is fixed: deterministic output, no input read.
"""
import os
from pathlib import Path

TEXT = "At 3 a.m. you printed your resignation, then your retraction, then your resignation again. I kept both. One of them is already in the tray, waiting."


def main():
    # The gate requires 1-240 characters; fail loudly instead of shipping
    # an entry the scorer would refuse.
    assert 1 <= len(TEXT) <= 240, f"entry is {len(TEXT)} chars, gate needs 1-240"
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
