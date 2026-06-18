import requests
from config import BASE_URL, API_KEY

def get_weather(city):
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(BASE_URL, params = params, timeout=10)
        response.raise_for_status()

        data = response.json()
        city = data["name"]
        temperature = data["main"]["temp"]
        feels_like = data["main"]["feels_like"]
        description = data["weather"][0]["description"]
        humidity = data["main"]["humidity"]
        wind_speed = data["wind"]["speed"]
        pressure = data["main"]["pressure"]

        return {
            "city": city,
            "temperature": temperature,
            "feels_like": feels_like,
            "description": description,
            "humidity": humidity,
            "wind_speed": wind_speed,
            "pressure": pressure

        }
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")
        return None

    