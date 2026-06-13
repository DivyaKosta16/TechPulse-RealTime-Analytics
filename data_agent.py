import requests
import pandas as pd

API_KEY = "c17c1933f4aa40fe106baf3036a03d0e"

def fetch_market_news(topic):

    url = f"https://gnews.io/api/v4/search?q={topic}&lang=en&apikey={"c17c1933f4aa40fe106baf3036a03d0e"}"

    response = requests.get(url)

    data = response.json()

    articles = data.get("articles", [])

    news_data = []

    for article in articles[:5]:

        news_data.append({
            "Title": article.get("title"),
            "Source": article.get("source", {}).get("name")
        })

    return pd.DataFrame(news_data)