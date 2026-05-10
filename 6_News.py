import streamlit as st

from src.news import get_market_news


st.title("📰 Market News")

if st.button("Load Latest News"):

    news = get_market_news()

    if not news:
        st.warning("No news found.")
    else:
        for item in news:
            st.subheader(item["title"])
            st.caption(item["publisher"])
            st.markdown(f"[Read More]({item['link']})")
            st.markdown("---")