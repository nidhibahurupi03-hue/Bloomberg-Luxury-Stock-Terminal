import streamlit as st
import plotly.graph_objects as go
from plotly.subplots import make_subplots

from src.data_fetcher import fetch_stock_data
from src.analysis import perform_analysis
from src.signals import generate_signal


st.title("🏠 Market Overview")

ticker = st.text_input(
    "Enter Ticker",
    "AAPL",
    key="overview_ticker"
)

col1, col2 = st.columns(2)

with col1:
    start = st.date_input(
        "Start Date",
        key="overview_start"
    )

with col2:
    end = st.date_input(
        "End Date",
        key="overview_end"
    )

if st.button(
    "Analyze Stock",
    key="overview_btn"
):

    df = fetch_stock_data(
        ticker,
        start,
        end
    )

    if df.empty:
        st.error("No data found")
        st.stop()

    results = perform_analysis(df)
    df = results["dataframe"]

    signal, emoji = generate_signal(df)

    a, b, c, d, e = st.columns(5)

    a.metric(
        "Current",
        f"{results['current_price']:.2f}"
    )

    b.metric(
        "High",
        f"{results['highest_price']:.2f}"
    )

    c.metric(
        "Low",
        f"{results['lowest_price']:.2f}"
    )

    d.metric(
        "Volatility",
        f"{results['volatility']:.4f}"
    )

    e.metric(
        "Signal",
        f"{emoji} {signal}"
    )

    fig = make_subplots(
        rows=3,
        cols=1,
        shared_xaxes=True,
        vertical_spacing=0.03,
        row_heights=[0.60, 0.20, 0.20]
    )

    fig.add_trace(
        go.Candlestick(
            x=df["Date"],
            open=df["Open"],
            high=df["High"],
            low=df["Low"],
            close=df["Close"],
            name="Price"
        ),
        row=1,
        col=1
    )

    fig.add_trace(
        go.Scatter(
            x=df["Date"],
            y=df["EMA20"],
            name="EMA20"
        ),
        row=1,
        col=1
    )

    fig.add_trace(
        go.Scatter(
            x=df["Date"],
            y=df["EMA50"],
            name="EMA50"
        ),
        row=1,
        col=1
    )

    fig.add_trace(
        go.Bar(
            x=df["Date"],
            y=df["Volume"],
            name="Volume"
        ),
        row=2,
        col=1
    )

    fig.add_trace(
        go.Scatter(
            x=df["Date"],
            y=df["RSI"],
            name="RSI"
        ),
        row=3,
        col=1
    )

    fig.update_layout(
        template="plotly_dark",
        height=1000,
        paper_bgcolor="#050505",
        plot_bgcolor="#050505"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )