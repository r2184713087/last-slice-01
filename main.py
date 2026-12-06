#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

Last Slice, One Line ($2, ends 2026-12-06 23:00 CST): one line, at most
140 characters, in the voice of the last slice of pizza left in the box
that nobody took.
"""
import os

LINE = "I've sat here since 8 p.m. watching you all pretend you're full — just eat me and stop negotiating with the box."

def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.strip() == LINE
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
