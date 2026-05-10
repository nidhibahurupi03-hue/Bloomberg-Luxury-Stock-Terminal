import yfinance as yf


def get_fundamentals(ticker):
    try:
        stock = yf.Ticker(ticker)
        info = stock.info

        return {
            "company": info.get("longName", "N/A"),
            "sector": info.get("sector", "N/A"),
            "industry": info.get("industry", "N/A"),
            "market_cap": info.get("marketCap", 0),
            "pe_ratio": info.get("trailingPE", 0),
            "eps": info.get("trailingEps", 0),
            "beta": info.get("beta", 0),
            "dividend_yield": info.get("dividendYield", 0),
            "fifty_two_high": info.get("fiftyTwoWeekHigh", 0),
            "fifty_two_low": info.get("fiftyTwoWeekLow", 0),
            "website": info.get("website", "N/A"),
            "summary": info.get("longBusinessSummary", "No summary available")
        }

    except Exception:
        return {
            "company": "N/A",
            "sector": "N/A",
            "industry": "N/A",
            "market_cap": 0,
            "pe_ratio": 0,
            "eps": 0,
            "beta": 0,
            "dividend_yield": 0,
            "fifty_two_high": 0,
            "fifty_two_low": 0,
            "website": "N/A",
            "summary": "No data"
        }