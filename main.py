#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction.

Writes a single line — the day the world ends, followed by a short
funny reason — to /output/entry.txt.

Revision note: A14 chosen over the other finalists — the centenary-of-the-
Moon-landing date (July 20, 2069) plus the twist "the Moon returns the
favour" beats a plain meteor joke; output verified byte-identical
before/after this revision.
"""
import os

TEXT = "July 20, 2069: on the centenary of the Moon landing, the Moon returns the favour — and lands on us."


def main():
    assert 1 <= len(TEXT) <= 200, "entry must be 1-200 characters"
    assert "\n" not in TEXT, "entry must be a single line"
    out = "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"Wrote {len(TEXT)} characters to {out}")


if __name__ == "__main__":
    main()
