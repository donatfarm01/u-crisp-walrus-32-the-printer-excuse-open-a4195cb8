#!/usr/bin/env python3
"""The Printer Excuse Open — write one excuse line to /output/entry.txt.

The line: the printer has stage fright — it only freezes when someone is
watching. No network, no secrets, no keypair, no arguments. The output is
a fixed string, so every run is byte-identical.
"""

import os

ENTRY = "The printer has stage fright — it only freezes when someone is watching."
OUT = "/output/entry.txt"


def main():
    os.makedirs("/output", exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(OUT, 0o644)


if __name__ == "__main__":
    main()
