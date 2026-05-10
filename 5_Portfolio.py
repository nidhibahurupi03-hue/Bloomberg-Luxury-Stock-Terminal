import streamlit as st
import pandas as pd

from src.data_fetcher import fetch_stock_data


st.title("💼 Portfolio Simulator")

capital = st.number_input(
    "Investment Amount ₹/$",
    value=100000
)

tickers = st.text_input(
    "Tickers (comma separated)",
    "AAPL,TSLA,INFY.NS"
)

if st.button(
    "Simulate Portfolio",
    key="portfolio_btn"
):

    ticker_list = [
        x.strip()
        for x in tickers.split(",")
    ]

    allocation = capital / len(ticker_list)

    rows = []

    for ticker in ticker_list:

        df = fetch_stock_data(
            ticker,
            "2024-01-01",
            "2026-01-01"
        )

        if not df.empty:

            start_price = float(df["Close"].iloc[0])
            latest_price = float(df["Close"].iloc[-1])

            shares = allocation / start_price
            current_value = shares * latest_price
            pnl = current_value - allocation

            rows.append([
                ticker,
                round(allocation, 2),
                round(current_value, 2),
                round(pnl, 2)
            ])

    portfolio = pd.DataFrame(
        rows,
        columns=[
            "Ticker",
            "Invested",
            "Current Value",
            "Profit/Loss"
        ]
    )

    st.dataframe(
        portfolio,
        use_container_width=True
    )

    total = portfolio["Current Value"].sum()

    st.success(
        f"Portfolio Value : {total:.2f}"
    )