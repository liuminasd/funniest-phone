#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say -- make.fun entry.

Writes one line to /output/entry.txt. No network, no input files,
no dependencies: fully deterministic and reproducible.

The joke lands because it is the phone's own voice: low battery,
so it has to talk fast, and the punchline is the owner's habit --
thousands of lunch photos, zero photos of the charger that keeps
the phone alive. Short enough to repeat, specific enough to sting.
"""

import os

LINE = "I'm at 1% battery, so listen fast: you have 4,000 photos of your lunch and not one single photo of your charger."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)

if __name__ == "__main__":
    main()
