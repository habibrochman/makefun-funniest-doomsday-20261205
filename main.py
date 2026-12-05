#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction.

Writes a single line — the day the world ends, followed by a short
funny reason — to /output/entry.txt.
"""
import os

TEXT = "July 20, 2069: on the centenary of the Moon landing, the Moon returns the favour — and lands on us."


def main():
    out = "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"Wrote {len(TEXT)} characters to {out}")


if __name__ == "__main__":
    main()
