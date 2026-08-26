import yfinance as yf
import pandas as pd


def fetch_stock_data(ticker, start, end):
    try:
        ticker = ticker.strip().upper()

        if not ticker:
            return pd.DataFrame()

        # Convert dates
        start = pd.to_datetime(start)
        end = pd.to_datetime(end)

        # Yahoo Finance end date is exclusive
        # Add one day so the selected end date is included
        end = end + pd.Timedelta(days=1)

        df = yf.download(
            ticker,
            start=start,
            end=end,
            auto_adjust=False,
            progress=False,
            group_by="column"
        )

        if df is None or df.empty:
            return pd.DataFrame()

        # Handle MultiIndex columns returned by yfinance
        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.get_level_values(0)

        df.reset_index(inplace=True)

        # Make sure Date is datetime
        df["Date"] = pd.to_datetime(df["Date"])

        # Required columns
        required_columns = [
            "Date",
            "Open",
            "High",
            "Low",
            "Close",
            "Volume"
        ]

        # Keep only available required columns
        available_columns = [
            col for col in required_columns
            if col in df.columns
        ]

        df = df[available_columns]

        # Numeric conversion
        for col in [
            "Open",
            "High",
            "Low",
            "Close",
            "Volume"
        ]:
            if col in df.columns:
                df[col] = pd.to_numeric(
                    df[col],
                    errors="coerce"
                )

        # Remove invalid rows
        df.dropna(
            subset=[
                "Open",
                "High",
                "Low",
                "Close"
            ],
            inplace=True
        )

        # Sort chronologically
        df.sort_values(
            "Date",
            inplace=True
        )

        df.reset_index(
            drop=True,
            inplace=True
        )

        return df

    except Exception as e:
        print("Data Fetch Error:", e)
        return pd.DataFrame()