#!/usr/bin/env python3
"""Entry program for the make.fun bounty "Call the Bitcoin number"
(u-clever-harbor-75-call-the-bitcoin-number-858dd2c2).

Writes one Bitcoin price call to the output directory: a definite price
for 00:00 UTC on 8 December 2026 followed by one sentence of reasoning.

The call was written for this bounty on 6 December 2026, about 47 hours
before the forecast moment, from live market data checked that morning:
Bitcoin traded at $43,196 (CoinGecko), down 27% in seven days from
$59,196, after the NSA/CISA/White House joint statement of 2 December
urging faster post-quantum migration, a record $4 billion of realized
losses on 3 December (Glassnode), and $3.62 billion of liquidations in
24 hours. The reasoning names the structural sellers still in the
market: Strategy is about $26 billion underwater on 852,500 coins bought
for $64.3 billion, miners are selling because power pays more than
hashrate, and ETF redemptions keep coming, so the next margin-call wave
breaks $40,000.

The output directory is taken from the MAKEFUN_OUTPUT_DIR environment
variable when set, otherwise it defaults to /output. The output file is
named entry.txt and the directory is created when it does not exist.
The program writes the text exactly once, then verifies the written
file is UTF-8 text of 1 to 280 characters, as the bounty gate requires,
and fails with a clear error otherwise.

Standard library only, no network access, no input files.
"""

import os
import sys

DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_ENV_VAR = "MAKEFUN_OUTPUT_DIR"
ENTRY_NAME = "entry.txt"

# The bounty gate: /output/entry.txt must be UTF-8 text of 1 to 280
# characters, not only white space.
MIN_CHARS = 1
MAX_CHARS = 280

# The call: one definite price for 00:00 UTC on 8 December 2026, plus one
# sentence of reasoning. 233 characters, inside the 1-280 gate.
ENTRY_TEXT = (
    "Bitcoin: $39,900 at 00:00 UTC on 8 December 2026. "
    "Strategy sits $26 billion underwater on 852,500 coins, miners sell "
    "because power pays more than hashrate, and ETF redemptions keep "
    "coming, so the next margin-call wave breaks $40,000."
)


def main() -> int:
    text = ENTRY_TEXT
    encoded = text.encode("utf-8")
    if not MIN_CHARS <= len(encoded) <= MAX_CHARS:
        print(
            f"error: entry is {len(encoded)} bytes, outside the "
            f"{MIN_CHARS}-{MAX_CHARS} gate",
            file=sys.stderr,
        )
        return 1
    output_dir = os.environ.get(OUTPUT_ENV_VAR) or DEFAULT_OUTPUT_DIR
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, ENTRY_NAME)
    with open(destination, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    with open(destination, "rb") as handle:
        written = handle.read()
    if written != encoded:
        print("error: written entry does not match the call", file=sys.stderr)
        return 1
    print(f"wrote {destination} ({len(encoded)} bytes, {len(text)} chars)")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
