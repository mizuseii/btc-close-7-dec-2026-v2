#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December — writes the entry text.

One exact Bitcoin price call and one sentence of concrete reasoning:
Bitcoin closes 7 December at $45,937.
"""
from pathlib import Path

ENTRY = "$45,937 — Bitcoin reclaims the 5 December session high as the oversold bounce extends after the $40,833 capitulation low flushed leveraged longs and buyers defended the $43,750 Murrey Math level."

def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
