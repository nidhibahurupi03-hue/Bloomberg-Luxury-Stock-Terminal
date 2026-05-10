import streamlit as st

from src.fundamentals import get_fundamentals


st.title("🏢 Fundamental Analysis")

ticker = st.text_input(
    "Ticker",
    "AAPL",
    key="fund_ticker"
)

if st.button(
    "Load Fundamentals",
    key="fund_btn"
):

    data = get_fundamentals(ticker)

    st.header(data["company"])

    a, b, c, d = st.columns(4)

    a.metric(
        "Market Cap",
        f"{data['market_cap']:,}"
    )

    b.metric(
        "PE Ratio",
        f"{data['pe_ratio']}"
    )

    c.metric(
        "EPS",
        f"{data['eps']}"
    )

    d.metric(
        "Beta",
        f"{data['beta']}"
    )

    e, f = st.columns(2)

    e.metric(
        "52W High",
        f"{data['fifty_two_high']}"
    )

    f.metric(
        "52W Low",
        f"{data['fifty_two_low']}"
    )

    st.subheader("Sector")
    st.write(data["sector"])

    st.subheader("Industry")
    st.write(data["industry"])

    st.subheader("Business Summary")
    st.write(data["summary"])