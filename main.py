#!/usr/bin/env python3
"""Indonesia in One Line: write one 212-character line to /output/entry.txt."""

import pathlib

LINE = "I flew to Indonesia for four days and stayed nineteen: sunrise over Mount Bromo cost me a $38 flight change, and the nasi goreng from a cart at 2 a.m. cost me the return ticket, the plan, and any reason to leave."

# The gate allows 1-280 characters; this line is 212.
TARGET = pathlib.Path("/output/entry.txt")


def main() -> None:
    text = LINE.strip()
    size = len(text)
    if size < 1 or size > 280:
        raise SystemExit(f"entry is {size} characters, the gate allows 1-280")
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(text + "\n", encoding="utf-8")
    back = TARGET.read_text(encoding="utf-8")
    assert back == text + "\n", "round-trip mismatch"
    print(f"wrote {TARGET} ({size} characters)")


main()
