import requests
import pandas as pd

API_KEY = "pub_1a953d6801af438c9d814cae7fadf5b3"

def fetch_market_news(topic):

    url = f"https://newsdata.io/api/1/news?apikey={API_KEY}&q={topic}&language=en"

    response = requests.get(url)

    print(response.status_code)
    print(response.text)

    data = response.json()

    print(data)

    articles = data.get("results", [])

    news_data = []

    for article in articles[:5]:

        news_data.append({
            "Title": article.get("title"),
            "Source": str(article.get("source_id")),
            "Published": article.get("pubDate"),
            "URL": article.get("link")
        })

    return pd.DataFrame(news_data)
    