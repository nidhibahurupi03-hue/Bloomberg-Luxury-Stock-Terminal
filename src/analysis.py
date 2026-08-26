import pandas as pd
import numpy as np


def calculate_rsi(series, period=14):
    delta = series.diff()

    gain = delta.where(delta > 0, 0.0)
    loss = -delta.where(delta < 0, 0.0)

    avg_gain = gain.rolling(
        window=period,
        min_periods=period
    ).mean()

    avg_loss = loss.rolling(
        window=period,
        min_periods=period
    ).mean()

    rs = avg_gain / avg_loss.replace(0, np.nan)

    rsi = 100 - (100 / (1 + rs))

    return rsi


def perform_analysis(df):

    # --------------------------------------------------
    # 1. Check data
    # --------------------------------------------------

    if df is None or df.empty:
        raise ValueError(
            "No stock data available. Please check the ticker or date range."
        )

    df = df.copy()

    # --------------------------------------------------
    # 2. Required columns
    # --------------------------------------------------

    required_columns = [
        "Open",
        "High",
        "Low",
        "Close",
        "Volume"
    ]

    missing_columns = [
        col for col in required_columns
        if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            "Missing columns: "
            + ", ".join(missing_columns)
        )

    # --------------------------------------------------
    # 3. Numeric conversion
    # --------------------------------------------------

    for col in required_columns:
        df[col] = pd.to_numeric(
            df[col],
            errors="coerce"
        )

    # Remove invalid price rows
    df = df.dropna(
        subset=[
            "Open",
            "High",
            "Low",
            "Close"
        ]
    )

    if df.empty:
        raise ValueError(
            "No valid stock price data available."
        )

    # --------------------------------------------------
    # 4. Daily Return
    # --------------------------------------------------

    df["Daily Return"] = df["Close"].pct_change()

    # --------------------------------------------------
    # 5. Moving Averages
    # --------------------------------------------------

    df["MA20"] = df["Close"].rolling(
        window=20,
        min_periods=1
    ).mean()

    df["MA50"] = df["Close"].rolling(
        window=50,
        min_periods=1
    ).mean()

    # --------------------------------------------------
    # 6. EMA
    # --------------------------------------------------

    df["EMA20"] = df["Close"].ewm(
        span=20,
        adjust=False
    ).mean()

    df["EMA50"] = df["Close"].ewm(
        span=50,
        adjust=False
    ).mean()

    df["EMA200"] = df["Close"].ewm(
        span=200,
        adjust=False
    ).mean()

    # --------------------------------------------------
    # 7. RSI
    # --------------------------------------------------

    df["RSI"] = calculate_rsi(
        df["Close"],
        period=14
    )

    # --------------------------------------------------
    # 8. Basic statistics
    # --------------------------------------------------

    current_price = float(
        df["Close"].iloc[-1]
    )

    highest_price = float(
        df["High"].max()
    )

    lowest_price = float(
        df["Low"].min()
    )

    avg_volume = float(
        df["Volume"].mean()
    )

    returns = df["Daily Return"].dropna()

    if len(returns) > 1:
        volatility = float(
            returns.std()
        )
    else:
        volatility = 0.0

    # --------------------------------------------------
    # 9. Return results
    # --------------------------------------------------

    return {
        "dataframe": df,
        "current_price": current_price,
        "highest_price": highest_price,
        "lowest_price": lowest_price,
        "avg_volume": avg_volume,
        "volatility": volatility
    }