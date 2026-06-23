import requests

API_KEY = "2bfbcb095763f089684f98c51c64471f"

def get_weather(city):

    url = (
        f"https://api.openweathermap.org/data/2.5/weather?"
        f"q={city}&appid={API_KEY}&units=metric"
    )

    response = requests.get(url)

    data = response.json()

    print(data)

    temperature = data["main"]["temp"]
    description = data["weather"][0]["description"]

    return temperature, description
print(API_KEY)