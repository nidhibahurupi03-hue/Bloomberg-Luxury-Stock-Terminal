import streamlit as st
import plotly.graph_objects as go

from src.data_fetcher import fetch_stock_data
from src.analysis import perform_analysis


st.title("📊 Technical Analysis")

ticker = st.text_input(
    "Ticker",
    "TSLA",
    key="tech_ticker"
)

col1, col2 = st.columns(2)

with col1:
    start = st.date_input(
        "Start Date",
        key="tech_start"
    )

with col2:
    end = st.date_input(
        "End Date",
        key="tech_end"
    )

if st.button(
    "Run Technical Analysis",
    key="tech_btn"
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

    st.subheader("EMA Trend System")

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=df["Date"],
            y=df["Close"],
            name="Close"
        )
    )

    fig.add_trace(
        go.Scatter(
            x=df["Date"],
            y=df["EMA20"],
            name="EMA20"
        )
    )

    fig.add_trace(
        go.Scatter(
            x=df["Date"],
            y=df["EMA50"],
            name="EMA50"
        )
    )

    fig.add_trace(
        go.Scatter(
            x=df["Date"],
            y=df["EMA200"],
            name="EMA200"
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

    st.subheader("RSI Meter")

    latest_rsi = float(df["RSI"].iloc[-1])

    if latest_rsi > 70:
        st.error(f"Overbought Zone : RSI {latest_rsi:.2f}")
    elif latest_rsi < 30:
        st.success(f"Oversold Zone : RSI {latest_rsi:.2f}")
    else:
        st.warning(f"Neutral RSI : {latest_rsi:.2f}")