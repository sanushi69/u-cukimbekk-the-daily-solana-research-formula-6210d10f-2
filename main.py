#!/usr/bin/env python3
"""Entry for make.fun bounty u-cukimbekk-the-daily-solana-research-formula-6210d10f.

Writes the Daily Solana Research Formula (chain-health desk angle) to
/output/entry.txt. The formula is a practical AI workflow: a daily
chain-health desk that reads Solana chain-health signals, scores them,
alerts on degradation, loops every 15 minutes, and guards against
rate limits, stale data and runaway cost.
"""

import os

FORMULA = (
    "SOLANA CHAIN-HEALTH DESK, 06:00 UTC. "
    "1) READ: validators.app slot time + vote delinquency, Helius leader schedule, "
    "Jito tip flow + bundle rate, Pyth SOL/USD confirms only. "
    "2) SCORE: slot >600ms=2, delinquency >5%=3, Jito tips +50%/1h=2, "
    "failed-tx >15%=2; total >=5 = DEGRADED. "
    "3) ALERT: DEGRADED->Telegram+PagerDuty, ack 15m; single 3->07:00 digest; "
    "dedupe chain+metric 6h, re-fire only if +1. "
    "4) LOOP q15m till 18:00 UTC; quiet day = one 'chain green' digest. "
    "5) GUARD: 429 backoff 60s x3, stale >10m = BLIND, no alerts; "
    "$3/day cap; dead-man 15m; Fri grade vs next-day SOL move, retune."
)


def main() -> None:
    # The judge compares the entry text as submitted: keep it a single
    # formula under the 600-char ceiling, with no trailing newline.
    assert FORMULA, "formula must not be empty"
    assert len(FORMULA) <= 600, f"formula is {len(FORMULA)} chars, over 600"
    assert "\n" not in FORMULA, "formula must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORMULA)
    print(f"wrote /output/entry.txt ({len(FORMULA)} chars, "
          f"{len(FORMULA.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
