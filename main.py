#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins: write one roast line (<=160 chars) to /output/entry.txt."""
import os

ENTRY = (
    "Dave from Sales demoed our AI agent that books meetings, then spent 47 minutes "
    "explaining to it that 'next Tuesday' is not a place in Ohio."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
