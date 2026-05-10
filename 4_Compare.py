import streamlit as st
import plotly.graph_objects as go

from src.data_fetcher import fetch_stock_data


st.title("⚔ Multi-Stock Compare")

tickers = st.text_input(
    "Enter tickers (comma separated)",
    "AAPL,TSLA,INFY.NS,RELIANCE.NS"
)

col1, col2 = st.columns(2)

with col1:
    start = st.date_input(
        "Start Date",
        key="compare_start"
    )

with col2:
    end = st.date_input(
        "End Date",
        key="compare_end"
    )

if st.button(
    "Compare Stocks",
    key="compare_btn"
):

    fig = go.Figure()

    ticker_list = [
        x.strip()
        for x in tickers.split(",")
    ]

    for ticker in ticker_list:

        df = fetch_stock_data(
            ticker,
            start,
            end
        )

        if not df.empty:
            fig.add_trace(
                go.Scatter(
                    x=df["Date"],
                    y=df["Close"],
                    name=ticker
                )
            )

    fig.update_layout(
        template="plotly_dark",
        height=700,
        paper_bgcolor="#050505",
        plot_bgcolor="#050505"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )