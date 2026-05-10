import pandas as pd
import numpy as np


def calculate_rsi(series, period=14):
    delta = series.diff()

    gain = delta.where(delta > 0, 0).rolling(period).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(period).mean()

    rs = gain / loss
    rsi = 100 - (100 / (1 + rs))

    return rsi


def perform_analysis(df):
    df = df.copy()

    # numeric conversion
    for col in ["Open", "High", "Low", "Close", "Volume"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # returns
    df["Daily Return"] = df["Close"].pct_change()

    # moving averages
    df["MA20"] = df["Close"].rolling(20).mean()
    df["MA50"] = df["Close"].rolling(50).mean()

    # EMA
    df["EMA20"] = df["Close"].ewm(span=20).mean()
    df["EMA50"] = df["Close"].ewm(span=50).mean()
    df["EMA200"] = df["Close"].ewm(span=200).mean()

    # RSI
    df["RSI"] = calculate_rsi(df["Close"])

    df = df.dropna()

    current_price = float(df["Close"].iloc[-1])
    highest_price = float(df["High"].max())
    lowest_price = float(df["Low"].min())
    avg_volume = float(df["Volume"].mean())
    volatility = float(df["Daily Return"].std())

    return {
        "dataframe": df,
        "current_price": current_price,
        "highest_price": highest_price,
        "lowest_price": lowest_price,
        "avg_volume": avg_volume,
        "volatility": volatility
    }