import requests

API_KEY = "Original_api"

def get_news():

    url = (
        f"https://newsapi.org/v2/everything?"
        f"q=india&sortBy=publishedAt&language=en&apiKey={API_KEY}"
    )
    response = requests.get(url)
    data = response.json()

    headlines = []

    for article in data.get("articles", [])[:5]:
        headlines.append(article["title"])

    return headlines

print(get_news())