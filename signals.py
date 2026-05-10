def generate_signal(df):
    latest = df.iloc[-1]

    rsi = latest["RSI"]
    price = latest["Close"]
    ema20 = latest["EMA20"]
    ema50 = latest["EMA50"]

    score = 0

    if rsi < 35:
        score += 1
    elif rsi > 70:
        score -= 1

    if ema20 > ema50:
        score += 1
    else:
        score -= 1

    if price > ema20:
        score += 1
    else:
        score -= 1

    if score >= 2:
        return "BUY", "🟢"
    elif score <= -1:
        return "SELL", "🔴"
    else:
        return "HOLD", "🟡"