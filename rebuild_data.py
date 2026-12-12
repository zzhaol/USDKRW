"""Rebuild the USD/KRW and KOSPI columns of the dataset from clean sources.

- USD/KRW: FRED series DEXKOUS (KRW per 1 USD, noon buying rate in New York)
- KOSPI:   Yahoo Finance ^KS11 (close)

The other columns do not change. Missing days (holidays) take the last
available value (max 5 days). The output keeps the same format, so
Project_Code.ipynb runs with no change.

Usage (local or Colab):
    pip install pandas yfinance
    python rebuild_data.py
"""
from pathlib import Path

import pandas as pd
import yfinance as yf

SRC = Path("XAU BTC Silver SP500 dataset.csv")
OUT = SRC  # overwrite in place; the old file stays in git history

FRED_URL = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=DEXKOUS&cosd=2007-12-01&coed=2025-02-01"


def main():
    df = pd.read_csv(SRC)
    dates = pd.to_datetime(df["Unnamed: 0"], format="%m/%d/%Y")

    krw = pd.read_csv(FRED_URL, index_col=0, parse_dates=True, na_values=".").iloc[:, 0].dropna()
    kospi = yf.download("^KS11", start="2007-12-01", end="2025-02-01",
                        auto_adjust=True, progress=False)["Close"].squeeze().dropna()
    kospi.index = kospi.index.tz_localize(None)

    new_krw = krw.reindex(dates, method="ffill", limit=5)
    new_kospi = kospi.reindex(dates, method="ffill", limit=5)

    check = pd.DataFrame({"old_KRW": df["KRW"].values, "new_KRW": new_krw.values,
                          "old_KRX": df["KRX"].values, "new_KRX": new_kospi.values},
                         index=dates)
    print(check.iloc[[0, len(check) // 2, -1]].round(1))
    print("Missing after fill:", int(new_krw.isna().sum()), "KRW,", int(new_kospi.isna().sum()), "KOSPI")

    df["KRW"] = new_krw.round(2).values
    df["KRX"] = new_kospi.round(2).values
    df.to_csv(OUT, index=False)
    print(f"Saved {OUT} ({len(df)} rows)")


if __name__ == "__main__":
    main()
