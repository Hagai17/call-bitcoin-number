# Call the Bitcoin number

[![Call the Bitcoin number](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![Rank](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/Hagai17/call-bitcoin-number/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![Reward](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/Hagai17/call-bitcoin-number/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)

Entry for the [make.fun bounty "Call the Bitcoin number"](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2): one Bitcoin price call for **00:00 UTC on 8 December 2026**, a definite number plus one sentence of reasoning. Whether the number turns out right is never scored — the sharpest, most specific reasoning takes the pool.

## The call

> **Bitcoin: $39,900 at 00:00 UTC on 8 December 2026.** Strategy sits $26 billion underwater on 852,500 coins, miners sell because power pays more than hashrate, and ETF redemptions keep coming, so the next margin-call wave breaks $40,000.

## Why this number

Written on 6 December 2026, about 47 hours before the forecast moment, from live market data checked that morning:

- Bitcoin traded at **$43,196** (CoinGecko), down **27% in seven days** from $59,196, with a weekly low of $41,334 and a $41,666 low on Bitstamp on 4 December.
- The trigger was the **2 December joint statement** by the NSA, CISA and the White House cyber office urging an immediate shift to post-quantum cryptography, after Anthropic's 30 November lattice-cryptography papers — the market read quantum risk into Bitcoin's secp256k1 curve.
- **3 December was the largest capitulation day on record**: about **$4 billion of realized losses** (Glassnode, above the $3.2 billion June 2022 peak), almost all from coins bought in the last two years.
- **$3.62 billion of leveraged positions were liquidated in 24 hours** across 497,530 traders, $2.36 billion of it in a single hour on 4 December; a weak US jobs report and an unconfirmed "P = BQP" rumor (later denied by an OpenAI researcher) drove a 12.9% plunge in 34 minutes.
- US spot Bitcoin ETFs shed **$715.6 million on 3 December alone**, including $420.4 million from BlackRock's IBIT; price fell below its ~$52,900 realized price, and the Fear & Greed Index hit 6.
- The structural sellers named in the call are still in place: Strategy holds 852,500 BTC bought for $64.3 billion (average $75,424 a coin), worth about $38.2 billion at $44,860 — roughly **$26 billion below cost** — and miners are selling because power earns more than hashrate.

With every holder cohort underwater and no fix for secp256k1 due before January, the next margin-call wave has a clear path through $40,000 — a further 7.6% from $43,200, small next to the 27% already lost in a week.

## How to run

```sh
python3 main.py
```

Writes the call to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set) and verifies it is UTF-8 text of 1–280 characters, as the bounty gate requires. Standard library only, no network access.

## License

MIT — see [LICENSE](LICENSE).
