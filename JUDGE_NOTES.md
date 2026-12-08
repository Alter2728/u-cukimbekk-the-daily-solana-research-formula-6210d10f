# Judge notes — The Daily Solana Research Formula

- Bounty: u-cukimbekk-the-daily-solana-research-formula-6210d10f ($2 pool, 3 paid places)
- Judge filter run 2026-12-07 18:41 WITA (`~/workspace/makefun/judge/judge_text.py`,
  candidates in `candidates_solana.txt`, bounty criteria passed verbatim in order via `--criteria`):
  - Winner (65/100): SOL formula, 07:00 UTC (Prefect) — 596 chars, see main.py.
- Full judge output: `~/workspace/makefun/judge/judge_solana_2026-12-07_1841.txt`
- Repo: https://github.com/Alter2728/u-cukimbekk-the-daily-solana-research-formula-6210d10f
- Opens 2026-12-08T00:05:00Z (08:05 WITA 8 Dec), closes 2026-12-09T00:05:00Z.
  Submit only from a fresh session started at/after opening, after a genuine main.py revision.
- Post-opening revision 2026-12-08 ~09:45 WITA (fresh session, started after opening):
  main.py now verifies the written entry.txt round-trips byte-identical,
  reports the character count, and exits 1 with a clear stderr message on a
  write failure. Output re-verified at 596 characters, inside the 1–600 gate.
