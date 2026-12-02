#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse entry.

Writes a single original excuse line to /output/entry.txt.
"""
import os
import sys

LINE = "Sorry I'm late, I accidentally joined a funeral procession on my commute and it felt rude to overtake the hearse."


def validate(text: str) -> None:
    # Gate checks: single line, 1-159 chars, non-whitespace, UTF-8, no controls.
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not (1 <= len(text) <= 159):
        raise ValueError(f"entry must be 1-159 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    for ch in text:
        if ord(ch) < 32 or ord(ch) == 127:
            raise ValueError("entry must not contain control characters")
    text.encode("utf-8")


def main() -> int:
    validate(LINE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} characters to {out_path}")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
