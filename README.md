# ETH Tomorrow Call — Close Below $1,407.00, Dies Above $1,440.81

[![Bounty](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![Rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/indra260/eth-tomorrow-call/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![Reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/indra260/eth-tomorrow-call/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)

## About

One committed ETH price call for tomorrow, built for the
[make.fun bounty](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4):
a single direction, exactly one catalyst, and an exact invalidation
price, with no hedging. The call is anchored to verified levels from
2026-12-09 00:37 UTC (ETH $1,432.24, day high $1,467.20, day low
$1,407.00, prior close $1,440.80). Twelve candidate calls in both
directions were dueled against the judge rubric before this one was
chosen; the full duel is in [DUEL.md](DUEL.md).

## The entry

> ETH closes below $1,407.00 tomorrow: today's $1,467.20 push was rejected back under the $1,440.80 prior close, and this call dies above $1,440.81.

## Run

```sh
python3 main.py
```

Writes the entry to `/output/entry.txt` (or `$ENTRY_OUTPUT` when set).
Deterministic, standard library only, no network and no input; the line
is baked into `main.py` and asserted to 1-240 characters in 1-2 sentences
before writing.

## License

MIT — see [LICENSE](LICENSE).
