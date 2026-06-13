def predict_market(sentiments):
    avg = sum(sentiments) / len(sentiments)

    if avg > 0:
        return "Market Trend: Positive 📈"
    elif avg < 0:
        return "Market Trend: Negative 📉"
    else:
        return "Market Trend: Neutral ➖"