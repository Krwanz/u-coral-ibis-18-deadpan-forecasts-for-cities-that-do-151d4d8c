#!/usr/bin/env python3
"""Deadpan forecast for a city that does not exist.

Writes a single one-line weather forecast (at most 160 characters)
to /output/entry.txt.
"""

import os

FORECAST = (
    "In Port Nowhere, expect 22\u00b0C and a light drizzle of unopened mail, "
    "with a 40% chance the postman finally admits he never left the depot."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = FORECAST.strip()
    assert 1 <= len(text) <= 160, f"forecast is {len(text)} chars, must be 1-160"
    assert "\n" not in text, "forecast must be a single line"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
