#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call.

Writes one sentence to /output/entry.txt: an exact BTC/USD close call
for tomorrow (Sunday 13 Dec 2026) plus the single catalyst behind it.

Thesis, fixed at build time from live market data on Sat 12 Dec 2026
(~15:00 UTC / 22:00 WIB):
  * BTC trades at $48,014 on CoinGecko, up 4.9% in 24h, after bouncing
    more than $2,000 off Friday's $45,617 low, where a leverage flush
    cleared the decks.
  * The weekly close is the trigger: a Sunday close above $46,492 snaps
    Bitcoin's nine-week losing streak, the longest slide of the year,
    after a 33% drawdown over the past 30 days.
  * Call: the rebound carries one more leg and BTC closes Sunday at
    $48,250, just above Saturday's $48,215 high, on the weekly-close
    momentum plus the cleared leverage.

The program runs with no network in the grading sandbox, so the call
is baked in as constants; nothing is fetched at run time.
"""

import os
import re

# --- The call (fixed at build time, Sat 12 Dec 2026 ~15:00 UTC) ---
CLOSE_CALL = "$48,250"          # exact BTC/USD close for Sun 13 Dec 2026
WEEKLY_LINE = "$46,492"         # weekly close above this snaps the streak
STREAK_WEEKS = 9                # consecutive weekly losses on the line
FLUSH_LOW = "$45,617"           # Friday's low, the leverage flush
DAY = "Sunday"

SENTENCE = (
    f"Bitcoin closes {DAY} at {CLOSE_CALL} as the weekly close above "
    f"{WEEKLY_LINE} snaps its {STREAK_WEEKS}-week losing streak after "
    f"Friday's {FLUSH_LOW} leverage flush."
)


def build_call() -> str:
    """Return the single-sentence price call."""
    return SENTENCE


def main() -> None:
    text = build_call()
    if not 1 <= len(text) <= 160:
        raise SystemExit(f"entry must be 1-160 chars, got {len(text)}")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    if "\n" in text or text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    if not re.search(r"\$\d{2},\d{3}", text):
        raise SystemExit("entry must name an exact BTC/USD price level")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text)


if __name__ == "__main__":
    main()
