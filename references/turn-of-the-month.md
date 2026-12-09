
# Turn-of-the-month effect

> **Most of the stock market's gains have clustered around month-end.**

| Level | Holding period | Markets | Runnable code |
|---|---|---|---|
| 🟢 Beginner | ~5 days a month | Equity index | [`code/strategies/turn_of_month.py`](../scripts/turn_of_month.py) |

## 💡 The idea in plain English

Hold the index only from the last trading day of the month through the first few trading days of the next, and stay in cash the rest of the time. Historically, a surprisingly large share of total equity returns arrived in that short window.

## 🤔 Why might it work?

- Pay-day and pension inflows hit at month-end, and fund managers dress up their portfolios before reporting.

## 📐 The rules

1. Buy at the close two days before month-end (so you own the last day's return).
2. Sell at the close of the 3rd trading day of the new month.
3. Otherwise hold cash or T-bills.

## 🗂️ Data you need

- Daily index prices

## ⚠️ How it fails (read this twice)

- Calendar effects are easy to data-mine. Ask why before believing one.
- Invested only ~25% of the time, so total return can lag buy-and-hold even when return per day invested is better.

## 🧪 Run it yourself

```bash
# clone this repository, then cd into it
pip install -r code/requirements.txt
python code/strategies/turn_of_month.py            # real data from Yahoo Finance
python code/strategies/turn_of_month.py --synthetic # offline, random data (a good strategy should NOT shine here)
python code/strategies/turn_of_month.py --plot      # save an equity curve PNG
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

- [Lesson 07 · Confidence intervals](https://hft.md/learn/confidence-intervals/)
- [t-statistic](https://hft.md/formulas/statistics/t-statistic/)
- [All 94 quant formulas](https://hft.md/formulas/) · [The full 21-lesson course](https://hft.md/learn/)

## 📄 Original research

Ariel, R. A. (1987). *A Monthly Effect in Stock Returns.* Journal of Financial Economics, 18(1). Also Lakonishok & Smidt (1988), Review of Financial Studies.

<sub>Search the title on Google Scholar or SSRN for a free version. Ask Claude to summarise it with the strategy-from-paper workflow.</sub>

> [!CAUTION]
> Educational content, not financial advice. Past performance in papers and backtests does not guarantee future results. Paper-trade first.
