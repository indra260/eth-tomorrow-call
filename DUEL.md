# Duel — ETH tomorrow price call

Anchor (verified 2026-12-09 00:37 UTC): ETH $1,432.24; day open $1,440.72,
high $1,467.20, low $1,407.00, prior close $1,440.80; -0.59% on the day,
about -14% in 7 days, about -32% in a month; fear index extreme.
No news catalyst was invented; every candidate uses only these levels.

Rubric (judge order): concreteness 40, committed direction 25, exactly one
catalyst 20, internal consistency 15. Gate: 1-240 chars, 1-2 sentences,
one direction, one catalyst, exact invalidation price, no hedge.

## Candidates

| # | Mechanism | Candidate | Score |
|---|-----------|-----------|-------|
| 1 | Rejection + target + reclaim kill | ETH closes below $1,407.00 tomorrow: today's $1,467.20 push was rejected back under the $1,440.80 prior close, and this call dies above $1,440.81. | 94 |
| 2 | Direction only, failed reclaim | ETH falls tomorrow because the $1,467.20 high could not hold above the $1,440.80 prior close, and this call dies above $1,467.21. | 82 |
| 3 | Lower highs / weekly slide | ETH closes lower tomorrow as lower highs persist after a 14% weekly slide, and this call dies above $1,467.21. | 74 |
| 4 | Monthly momentum | ETH closes below $1,407.00 tomorrow because a 32% monthly slide has no base yet, and this call dies above $1,440.81. | 76 |
| 5 | Support held, bounce | ETH rises tomorrow because $1,407.00 held as the day's low, and this call dies below $1,406.99. | 80 |
| 6 | Extreme-fear washout reversal | ETH closes above $1,467.20 tomorrow after extreme fear marked a 32% monthly washout, and this call dies below $1,406.99. | 72 |
| 7 | Short squeeze trigger | ETH rises tomorrow once shorts cover above the $1,440.80 prior close, and this call dies below $1,406.99. | 66 |
| 8 | Liquidity sweep continuation | ETH closes below $1,407.00 tomorrow as the day's low gets swept for stops, and this call dies above $1,440.81. | 78 |
| 9 | Intraday recovery | ETH rises tomorrow because buyers already lifted it from $1,407.00 to $1,432.24, and this call dies below $1,406.99. | 79 |
| 10 | Rejection, wide kill | ETH closes lower tomorrow after rejection at $1,467.20, and this call dies above $1,467.21. | 81 |
| 11 | Mean reversion to prior close | ETH closes above $1,440.80 tomorrow because a -0.59% day inside extreme fear is overdone, and this call dies below $1,406.99. | 68 |
| 12 | Sentiment continuation | ETH closes below $1,407.00 tomorrow because extreme fear is still intensifying, and this call dies above $1,440.81. | 65 |

## Head-to-head (top three)

- #1 vs #2: #2 is safe but vague — "falls" has no destination and its kill
  price sits at the day high, far from the catalyst level. #1 names the
  target close, the rejection, and a kill one cent above the level the
  catalyst says must stay lost. #1 wins on concreteness.
- #1 vs #10: #10 has the same rejection but no target and a wide kill;
  a judge scoring concreteness first has less to grade. #1 wins.
- #1 vs #5 (best long): #5 is internally clean, but "the low held" is a
  weaker single catalyst than a rejection back under the prior close, and
  it carries no target. The downtrend context (-14% week, -32% month)
  also fights #5 while it backs #1. #1 wins.

## Winner

#1. One direction (close below the day low), one catalyst (rejection of
the $1,467.20 push back under the $1,440.80 prior close), exact
invalidation one cent above that prior close. Target distance from
$1,432.24 is about $25 down versus about $9 to invalidation, so the
geometry agrees with the direction instead of fighting it.
