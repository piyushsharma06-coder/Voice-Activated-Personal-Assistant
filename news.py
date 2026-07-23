# ==========================================================
# News Module
# Author : Piyush Ranjan
# Description:
# Fetches the latest news headlines using NewsAPI.
# ==========================================================

import requests
from config import NEWS_API_KEY


def get_news(max_headlines=5):

    if not NEWS_API_KEY:
        return ["News API key is missing."]

    url = "https://newsapi.org/v2/top-headlines"

    params = {
        "country": "us",
        "pageSize": max_headlines,
        "apiKey": NEWS_API_KEY
    }

    try:
        response = requests.get(url, params=params, timeout=10)

        print("Status Code:", response.status_code)

        data = response.json()

        print(data)

        if response.status_code != 200:
            return [data.get("message", "Unknown error")]

        articles = data.get("articles", [])

        if len(articles) == 0:
            return ["No news articles were returned by the API."]

        news = []

        for article in articles:
            source = article.get("source", {}).get("name", "Unknown Source")
            title = article.get("title", "No Title")
            news.append(f"{title} ({source})")

        return news

    except Exception as e:
        return [str(e)]


if __name__ == "__main__":

    print("=" * 45)
    print("        Shivans News Assistant")
    print("=" * 45)

    headlines = get_news()

    print("\nTop Headlines:\n")

    for i, headline in enumerate(headlines, 1):
        print(f"{i}. {headline}")