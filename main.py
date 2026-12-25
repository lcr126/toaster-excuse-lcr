#!/usr/bin/env python3
"""Toaster excuse entry: writes one first-person toaster line to /output/entry.txt."""
import os

LINE = (
    "You cranked me to seven, ignored my crumb tray since March, and walked off, "
    "so I did the only honest thing left: I cremated your bagel."
)

def main():
    line = LINE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 160, f"entry must be 1-160 chars, got {len(line)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")

if __name__ == "__main__":
    main()
