"""The Daily Solana Research Formula (make.fun bounty) — v2.

One text, at most 600 characters: a practical AI workflow formula
for automating daily Solana market research and alerting.
Judge-filtered winner (65/100): ordered loop with named sources,
real thresholds, alert routing and dedupe, and failure handling.

Run: python3 main.py
Output: $MAKEFUN_OUTPUT_DIR/entry.txt (falls back to /output/entry.txt)
"""

import os
import sys

MAX_CHARS = 600

TEXT = 'SOL formula, 07:00 UTC (Prefect). 1) FETCH: CoinGecko price/mcap, Birdeye liquidity, Helius active addresses + failed-txn rate, Dune SOL dashboard, LunarCrush Galaxy Score. 2) CHECK: price vs 50d MA, volume >2.5x median, new pair liquidity >$100k/1h, whale flow >$10M, sentiment swing >20pts. 3) DECIDE: 2 triggers="watch", 3+="act"; GPT-4o-mini writes 3-bullet rationale with numbers. 4) ALERT: "act"->Telegram now; "watch"->19:00 UTC digest; suppress repeats 8h, cap 5/day; Sundays only "act" fires. 5) SAFETY: per-API rate limits, 5-min cache, retry x3, 2 failures -> Telegram "pipeline down".'

assert 1 <= len(TEXT) <= MAX_CHARS and TEXT.strip()


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(TEXT)
        # Verify the written file round-trips exactly (catches encoding/newline drift).
        with open(path, encoding="utf-8", newline="") as f:
            written = f.read()
    except OSError as exc:
        print(f"error: cannot write the entry to {out_dir}: {exc}", file=sys.stderr)
        raise SystemExit(1)
    assert written == TEXT, f"entry.txt mismatch: wrote {len(TEXT)} chars, read {len(written)}"
    print(f"wrote {path}: {len(TEXT)} chars (gate 1-{MAX_CHARS})")


if __name__ == "__main__":
    main()
