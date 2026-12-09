
# Overnight vs intraday returns

> **Where in the day do stock returns actually come from?**

| Level | Holding period | Markets | Runnable code |
|---|---|---|---|
| 🟡 Intermediate | Daily | Indices, stocks | [`code/strategies/overnight_vs_intraday.py`](../scripts/overnight_vs_intraday.py) |

## 💡 The idea in plain English

Split each day's return into the part earned overnight (close → next open) and the part earned during trading hours (open → close). For many markets the overnight part has carried most of the long-run gains. This is more a research lens than a ready strategy.

## 🤔 Why might it work?

- Different investor types dominate each session (e.g. institutions trade near the close, retail near the open), creating a “tug of war”.
- Holding risk overnight, when you can't trade, may demand a premium.

## 📐 The rules

1. Compute overnight = open_t / close_{t-1} − 1 and intraday = close_t / open_t − 1.
2. Compare cumulative returns, Sharpe and drawdowns of each leg.
3. If you trade it, include two spreads per day and test on the instrument you'd actually use.

## 🗂️ Data you need

- Daily open and close prices

## ⚠️ How it fails (read this twice)

- Costs: two trades a day destroy most retail implementations.
- Adjusted prices on free data sources can distort opens around dividends.

## 🧪 Run it yourself

```bash
# clone this repository, then cd into it
pip install -r code/requirements.txt
python code/strategies/overnight_vs_intraday.py            # real data from Yahoo Finance
python code/strategies/overnight_vs_intraday.py --synthetic # offline, random data (a good strategy should NOT shine here)
python code/strategies/overnight_vs_intraday.py --plot      # save an equity curve PNG
```

<sub>Opens this repo in Claude Code with the prompt ready. Review it, then press enter.</sub>

## 🤖 Learn it with Claude: one click each

| What you want | Click |
|---|---|
| Explain it simply + quiz me | ▶ Ask Claude |
| Write the full Python backtest | ▶ Ask Claude |
| Tear it apart like a skeptical PM | ▶ Ask Claude |
| Research variations worth testing | ▶ Ask Claude |

## 📘 Learn the maths behind it

- [Simple vs log returns](https://hft.md/formulas/time-series/simple-vs-log-returns/)
- [Lesson 07 · Confidence intervals](https://hft.md/learn/confidence-intervals/)
- [All 94 quant formulas](https://hft.md/formulas/) · [The full 21-lesson course](https://hft.md/learn/)

## 📄 Original research

Lou, D., Polk, C. & Skouras, S. (2019). *A Tug of War: Overnight Versus Intraday Expected Returns.* Journal of Financial Economics, 134(1).

<sub>Search the title on Google Scholar or SSRN for a free version. Ask Claude to summarise it with the strategy-from-paper workflow.</sub>

> [!CAUTION]
> Educational content, not financial advice. Past performance in papers and backtests does not guarantee future results. Paper-trade first.
