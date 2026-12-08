[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/inifikry/daily-solana-formula-makefun/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/inifikry/daily-solana-formula-makefun/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

# The Daily Solana Research Formula

A practical AI workflow formula that automates daily Solana market research
and alerting, as a program that writes the formula to `/output/entry.txt`.

## The loop

Runs daily at 06:00 UTC via cron:

1. **Pull** — Birdeye (price/volume), Helius RPC (on-chain tx + new mints),
   Solscan (whale wallets), LunarCrush (sentiment), DefiLlama (TVL).
2. **Signal** — a signal needs 2 or more of: 24h volume over 2x the 7-day
   average, TVL up 5%, whale inflow over $1M, sentiment up 30%.
3. **Summarise** — GPT-4o-mini turns the top 5 movers into 3 bullets.
4. **Alert** — Telegram bot; dedupe per token + signal for 6 hours; quiet
   hours 00:00–06:00 UTC unless SOL drops 8%.
5. **Log & survive** — log to SQLite; retry 3x with backoff on 429; a
   missing feed raises a `DATA GAP` alert and the run skips, never acting
   blind.

## Run

```sh
python3 main.py
```

Writes `/output/entry.txt` (UTF-8, 1–600 characters, deterministic).
