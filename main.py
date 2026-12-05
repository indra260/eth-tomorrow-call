#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins $3.

Deterministic program that writes one short ETH forecast for tomorrow
(6 Dec 2026) to /output/entry.txt: a price call, a causal thesis, and a
checkable invalidation level.

The call is built from the verified market snapshot of 5 Dec 2026 ~23:40 WIB
(16:40 UTC): ETH ~$1,296 on Binance, down ~16.6% on the day after opening
$1,414 and flushing to an intraday low of $1,243 — a new cycle low — inside
a ~$3.7B cross-crypto liquidation wave. Spot ETH ETFs lost a net $155.3M
on 3 Dec. ETH is down ~21% over 7 days and ~37% over 30 days.

Thesis: the $1,243 low flushed leveraged longs and spent the forced
selling, so dip bids lift ETH back toward the $1,340 breakdown shelf —
a ~3.5% bounce off a capitulation low, not a trend reversal.
Invalidation: a daily close below $1,243 reopens $1,200 and kills
the bounce.

Verified 5 Dec 2026: the entry is 285 characters, two sentences, and
every run writes the same bytes.

Stdlib only, no network, no randomness, no time dependence: the same bytes
are written on every run.
"""

import os

ENTRY = (
    "ETH closes tomorrow at $1,342: the $1,243 low flushed leveraged longs "
    "in the $3.7B cross-crypto liquidation wave, and with that forced "
    "selling spent, dip bids lift ETH back toward the $1,340 breakdown "
    "shelf. Invalidation: a daily close below $1,243 reopens $1,200 and "
    "kills the bounce."
)


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 600):
        raise SystemExit(f"entry length {len(text)} outside 1-600 chars")
    # The brief wants a price call, a thesis and an invalidation: two
    # sentences, the second carrying the checkable invalidation level.
    sentences = [s for s in text.split(". ") if s.strip()]
    if len(sentences) != 2:
        raise SystemExit(f"entry has {len(sentences)} sentences, want 2")
    if "Invalidation" not in text or text.count("$") < 4:
        raise SystemExit("entry must carry an invalidation and its levels")
    if not text.startswith("ETH closes tomorrow at $1,342"):
        raise SystemExit("entry must open with the single call price")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
