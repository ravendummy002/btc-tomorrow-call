#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

Writes tomorrow's BTC call to /output/entry.txt. The call is baked in at
build time because the grading sandbox has no network. It is anchored to
the live BTC price at build time: ~$46,700 on 8 Dec 2026 ~10:15 WIB
(CoinGecko $46,671, Coinbase $46,695.60, Binance $46,713.06).
"""

import os

CALL = (
    "Tomorrow BTC pushes to $50,000 as traders front-run the Fed's "
    "10 December rate decision, with the BlackRock-led quantum-resistant "
    "signature plan keeping the post-crash bounce alive. "
    "The call dies on a daily close below $45,800."
)


def main() -> None:
    path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(CALL)


if __name__ == "__main__":
    main()
