#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December — writes the entry text.

One exact Bitcoin price call and one sentence of concrete reasoning:
Bitcoin closes 7 December at $45,937.
"""
import os

# Research basis: Dec 5 low $40,832.87 (capitulation flush), Dec 5 session
# high $45,937.50 reclaimed, $43,750 Murrey Math level defended.
ENTRY = "$45,937 — Bitcoin reclaims the 5 December session high as the oversold bounce extends after the $40,833 capitulation low flushed leveraged longs and buyers defended the $43,750 Murrey Math level."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
