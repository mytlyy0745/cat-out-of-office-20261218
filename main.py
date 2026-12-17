#!/usr/bin/env python3
"""Cat's Out-of-Office — make.fun judged-artifact entry.

Writes a single one-line out-of-office auto-reply, as set up by a cat
whose human is away on vacation, to /output/entry.txt.
"""

import os

ENTRY = (
    "Auto-reply: The human's on vacation; I'm acting manager. "
    "Your email has been sat on, filed under the couch, urgent "
    "only if it contains tuna. Reply after my 16-hour nap: "
    "3 a.m., loudly. — The Cat"
)


def main() -> None:
    text = ENTRY + "\n"
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    print(ENTRY)
    print(f"characters (including trailing newline): {len(text)}")


if __name__ == "__main__":
    main()
