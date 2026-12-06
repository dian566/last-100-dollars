#!/usr/bin/env python3
"""What You'd Do With Your Last $100 — writes one honest spending plan to /output/entry.txt.

One line, 280 characters or fewer: exactly what the last $100 gets spent on
and why — concrete, honest, understood in a single read.
"""

import os

ENTRY = "Rice, eggs, soy sauce, and a bus pass. Fifty bucks feeds me for a month, thirty gets me to every interview in town, and the last twenty buys the coffee I bring to the one that hires me."
MAX_LEN = 280

def validate(entry):
    """The gate requires UTF-8 text of 1 to 280 characters, not only whitespace."""
    if not isinstance(entry, str):
        raise TypeError("entry must be a string")
    entry.encode("utf-8")  # raises UnicodeEncodeError on non-UTF-8 content
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(entry) <= MAX_LEN:
        raise ValueError(f"entry must be 1-{MAX_LEN} characters, got {len(entry)}")
    return entry

def main():
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)

if __name__ == "__main__":
    main()
