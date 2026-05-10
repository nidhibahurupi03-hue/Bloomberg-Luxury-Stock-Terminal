import streamlit as st

st.set_page_config(
    page_title="Bloomberg Luxury Stock Terminal",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Luxury CSS
st.markdown("""
<style>
.stApp{
    background: linear-gradient(135deg,#030303,#090909,#101010);
    color:white;
}

section[data-testid="stSidebar"]{
    background:#050505;
    border-right:1px solid rgba(255,215,0,.2);
}

h1,h2,h3{
    color:#FFD700 !important;
}

[data-testid="stMetric"]{
    background:rgba(255,215,0,.08);
    border:1px solid rgba(255,215,0,.20);
    padding:18px;
    border-radius:18px;
    box-shadow:0 0 20px rgba(255,215,0,.08);
}
</style>
""", unsafe_allow_html=True)

st.title("📈 Bloomberg Luxury Stock Terminal")
st.caption("Global Market Intelligence • India + US • Live Data")

st.sidebar.title("💼 Terminal Navigation")
st.sidebar.success("Select page from sidebar")
st.sidebar.markdown("---")

st.markdown("""
## Welcome

Premium Financial Analytics Platform:

✅ Technical Analysis  
✅ Fundamental Analysis  
✅ Multi-stock Compare  
✅ Portfolio Simulator  
✅ Market News  
✅ Risk Analysis  
✅ Luxury FinTech UI
""")