# news_fetcher.py
import requests
import os
from dotenv import load_dotenv

load_dotenv()
NEWS_API_KEY = os.getenv("NEWS_API_KEY")

def get_latest_news(query="technology"):
    url = f"https://newsapi.org/v2/top-headlines?q={query}&language=en&apiKey={NEWS_API_KEY}"
    try:
        response = requests.get(url)
        data = response.json()

        if data.get("status") != "ok" or not data.get("articles"):
            return None

        articles = data["articles"][:5]
        headlines = [f"{i+1}. {article['title']}" for i, article in enumerate(articles)]
        return "\n".join(headlines)

    except Exception as e:
        return None
