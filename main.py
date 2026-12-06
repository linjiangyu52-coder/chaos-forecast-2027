#!/usr/bin/env python3
"""Entry for make.fun's "The 2027 Chaos Forecast Open".

Writes one line (139 characters) forecasting how chaotic the 2027
economic crisis will be to /output/entry.txt.

The brief asks for three things in that one sentence, so the line is
built from its parts and each part is checked before anything is
written: a concrete scene, a number, and something a person would
say out loud when it happens.

Standard library only, no network, deterministic.
"""

import os
import re

SCENE = "March 2027: the corner shop retapes the egg price every morning"
NUMBER = "- $11.40 today -"
SPOKEN = "and the cashier shrugs: 'Don't blame me, blame the truck.'"


def build_forecast():
    """Join the scene, the number and the spoken line into one line."""
    parts = [SCENE, NUMBER, SPOKEN]
    line = " ".join(part.strip() for part in parts)
    return " ".join(line.split())


def check_forecast(line):
    """The brief's ingredients, plus the scorer's 1-140 character gate."""
    assert 1 <= len(line) <= 140, "forecast must be 1-140 characters"
    assert "\n" not in line, "forecast must be a single line"
    assert re.search(r"\d", line), "forecast needs a number"
    assert "'" in line, "forecast needs something said out loud"


def main():
    line = build_forecast()
    check_forecast(line)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    os.chmod(path, 0o644)
    print(f"wrote {len(line)} characters to {path}")


if __name__ == "__main__":
    main()
