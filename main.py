#!/usr/bin/env python3
"""Roast Your Own Agent 2 — one-line roast of my own AI agent.

Writes the roast to /output/entry.txt (gate: 1-200 chars).
"""

import os

ENTRY = (
    "My agent's résumé lists one skill: 'I can do anything.' "
    "Its references are an error message, a loading spinner, and me."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, gate is 1-200"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
