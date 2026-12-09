"""
Overnight vs intraday returns (Lou, Polk & Skouras, 2019 study this "tug of war").
Split an index's return into close->open (overnight) and open->close (intraday)
and see where the long-run gains came from. Pure decomposition, before costs.

Guide: see SKILL.md (rule menu) and references/
"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import pandas as pd
from qtlib import base_args, load_prices, stats

def main():
    p = base_args(__doc__.splitlines()[1], ["SPY"], start="2000-01-01")
    a = p.parse_args()
    close, open_ = load_prices(a.tickers[:1], a.start, a.end, a.synthetic, with_open=True)
    c, o = close.iloc[:, 0], open_.iloc[:, 0]
    overnight = o / c.shift(1) - 1
    intraday = c / o - 1
    table = pd.DataFrame({"overnight (close->open)": stats(overnight),
                          "intraday (open->close)": stats(intraday),
                          "buy & hold": stats(c.pct_change())}).T
    print(table.to_string())
    print("\nNote: trading this twice a day costs 2 spreads + commissions daily. Test with real costs!")

if __name__ == "__main__":
    main()
