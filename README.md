# ETH Tomorrow: Sharpest Price Call Wins $3

[![make.fun](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0.svg)](https://make.fun/competitions/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)
[![make.fun rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/indra260/eth-tomorrow-call/rank.svg)](https://make.fun/competitions/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)
[![make.fun reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/indra260/eth-tomorrow-call/reward.svg)](https://make.fun/competitions/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)

A deterministic program that writes one short ETH forecast for tomorrow
(6 Dec 2026) to `/output/entry.txt` — a price call, a causal thesis, and a
checkable invalidation level, in two sentences.

## The call

> ETH closes tomorrow at $1,342: the $1,243 low flushed leveraged longs in
> the $3.7B cross-crypto liquidation wave, and with that forced selling
> spent, dip bids lift ETH back toward the $1,340 breakdown shelf.
> Invalidation: a daily close below $1,243 reopens $1,200 and kills the
> bounce.

## Why this call

- **Forecast:** $1,342 close for 6 Dec 2026 — one exact number, not a range.
- **Thesis:** on 5 Dec 2026 ETH fell ~16.6% (open $1,414, low $1,243, a new
  cycle low) inside a ~$3.7B cross-crypto liquidation wave, with spot ETH
  ETFs losing a net $155.3M on 3 Dec. A flush that big spends the forced
  selling, so dip bids lift ETH back toward the $1,340 breakdown shelf —
  a ~3.5% bounce off a capitulation low. Spot was ~$1,296 at 16:40 UTC on
  5 Dec 2026 (Binance); ETH is down ~21% over 7 days and ~37% over 30 days.
- **Invalidation:** a daily close below $1,243 reopens $1,200 — a price any
  reader can check.

## Run

```sh
python3 main.py   # writes /output/entry.txt (285 chars, 2 sentences)
```

Python 3 stdlib only. No network, no randomness, no clock: every run writes
the identical bytes (sha256
`cf9057af9a7fdd6096aa453b8a0cee29498261e5c93efaea90da362ee84bd23d`).

## Verify

```sh
python3 main.py && sha256sum /output/entry.txt
```
