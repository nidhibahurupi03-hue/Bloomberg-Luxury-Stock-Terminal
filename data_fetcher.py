import yfinance as yf
import pandas as pd


def fetch_stock_data(ticker, start, end):
    try:
        df = yf.download(
            ticker,
            start=start,
            end=end,
            auto_adjust=True,
            progress=False
        )

        if df.empty:
            return pd.DataFrame()

        df.reset_index(inplace=True)

        # flatten columns if multiindex
        df.columns = [
            c[0] if isinstance(c, tuple) else c
            for c in df.columns
        ]

        return df

    except Exception:
        return pd.DataFrame()