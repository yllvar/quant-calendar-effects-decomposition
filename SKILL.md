---
name: calendar-effects-decomposition
description: Calendar-window effects and return decomposition on the qtlib engine — turn-of-the-month (hold only around month-end), Halloween/Sell-in-May seasonality, and overnight-vs-intraday return splitting (before-costs decomposition). Use when the hypothesis is about *when* in the calendar returns accrue, or splitting close-to-open vs open-to-close returns.
license: MIT (code) / CC BY 4.0 (prose) — see LICENSE
---

# Calendar effects & decomposition

## When to use / when not

- Use when: the edge claim is calendar-based (specific days/months) or the question is where returns accrue (night vs day).
- Do not use for: signal-based strategies (trend/ranking skills); intraday execution timing (needs a tick harness, phase-2 microstructure skill).

## Rule menu (script → guide)

| Rule | Script (`scripts/`) | Guide (`references/`) | Notes |
|---|---|---|---|
| Turn of the month | `turn_of_month.py` | `turn-of-the-month.md` | SPY held last trading day → +`--days-after 3`, else cash |
| Halloween effect | (adapt turn_of_month) | `halloween-sell-in-may.md` | guide-only: Nov–Apr vs May–Oct; trivial calendar extension |
| Overnight vs intraday | `overnight_vs_intraday.py` | `overnight-vs-intraday.md` | **decomposition only** (open prices, `stats()`), before costs — by design |

## Workflow

1. State the calendar hypothesis and the mechanism (payroll flows, risk-premium seasonality) *before* testing; calendar effects are data-mining prone — few, pre-registered windows only.
2. Turn-of-month/Halloween: binary calendar weights → `backtest(..., lag=1)` so the window starts next bar; report net of costs vs buy-and-hold (the benchmark is the whole point).
3. Overnight decomposition: `load_prices(..., with_open=True)`, overnight = open/prev-close − 1, intraday = close/open − 1; present the `stats()` table and the printed cost warning — trading twice daily costs 2 spreads + commissions daily, so gross decomposition ≠ tradable edge.
4. `--synthetic` first for the backtest scripts (note: synthetic has no calendar structure by construction — a "result" there is meaningless beyond code correctness).
5. Judge: does the window survive costs and the hold-out? Most calendar effects shrink post-publication; say so.

## Worked example

Decomposition excerpt: 'Overnight leg compounds to X% vs intraday Y% (before costs, gross) — but round-trip daily costs 2 spreads + commissions, so the split is descriptive, not automatically tradable.'

## Decision table

| Situation | Action |
|---|---|
| Request matches this skill's description | Follow the workflow above |
| Request fits a sibling skill better | Route there (see *When to use / when not*) |
| Run under `--synthetic` looks brilliant | Leakage/bug hunt before any real-data claim |
| Inputs missing (market, size, dates) | Ask one question; otherwise use stated defaults and say so |

## Failure modes

Calendar-window fishing (trying every month/day combo); presenting before-costs overnight drift as a tradable edge; synthetic data has no calendar structure (correctness check only).

## Troubleshooting

- **`ModuleNotFoundError: qtlib`** — run scripts from this repo (`python scripts/<name>.py ...`); qtlib is vendored beside them.
- **`No data downloaded`** — check tickers/internet, or run `--synthetic` offline.
- **Brilliant results on `--synthetic`** — that's leakage, not edge: hunt same-bar fills/full-sample stats before trusting real-data output.
- **NaN/empty early rows** — expected: long lookbacks need a burn-in period.
- **`--plot` PNGs** are written to your current directory.

## References

- `references/turn-of-the-month.md` · `references/halloween-sell-in-may.md` · `references/overnight-vs-intraday.md`
- `references/glossary.md` — plain-English terms, when present.

## Scripts

Vendored qtlib (`scripts/qtlib.py`, pinned in `.factory.lock.json`) + `scripts/turn_of_month.py`, `scripts/overnight_vs_intraday.py`. `pip install -r scripts/requirements.txt`.
