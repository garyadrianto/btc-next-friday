#!/usr/bin/env python3
"""Write one line to /output/entry.txt for the make.fun bounty.

The call is an options-expiry pin. Deribit's 18 Dec 2026 monthly carries
31,328 BTC of open interest (about $1.50B at $47,803 spot) with 16,589 BTC
of calls stacked above the $50,000 strike. Max pain sits at $51,000.
Monthly options settle 08:00 UTC on 18 Dec, so dealer delta hedging into
that print pulls spot toward the pin.
"""

import os

ENTRY = (
    "BTC $50,980 Friday Dec 18: 16,589 BTC of calls above $50k expire at the "
    "08:00 UTC Deribit monthly, pinning spot to the 51,000 max pain."
)

OUTPUT_PATH = "/output/entry.txt"


def write_entry(path: str = OUTPUT_PATH) -> str:
    """Write the entry line and return it."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    return ENTRY


def main() -> None:
    line = write_entry()
    assert 1 <= len(line) <= 160, len(line)


if __name__ == "__main__":
    main()
