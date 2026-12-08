#!/usr/bin/env python3
"""Daily Solana Research Formula - make.fun entry.

Writes a practical AI workflow formula for automating daily Solana
market research and alerting to /output/entry.txt (1-600 characters).
Standard library only; deterministic output.
"""

import os

FORMULA = (
    "DAILY SOLANA RESEARCH LOOP (06:00 UTC, cron): "
    "1) Pull Birdeye price/volume, Helius RPC on-chain tx + new mints, "
    "Solscan whale wallets, LunarCrush sentiment, DefiLlama TVL. "
    "2) Signal needs 2+: 24h vol >2x 7d avg, TVL +5%, whale inflow >$1M, "
    "sentiment +30%. "
    "3) GPT-4o-mini summarises top 5 movers in 3 bullets. "
    "4) Alert via Telegram bot; dedupe token+signal 6h; quiet 00-06 UTC "
    "unless SOL -8%. "
    "5) Log SQLite; retry 3x backoff on 429; cap LLM $0.50/day; "
    "missing feed = 'DATA GAP' alert, skip, never act blind."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
