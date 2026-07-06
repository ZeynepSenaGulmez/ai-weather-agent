import os
import requests

from dotenv import load_dotenv
from src.models.weather import Weather


class WeatherService:

    def __init__(self):
        load_dotenv()
        self.api_key = os.getenv("OPENWEATHER_API_KEY")

    def get_weather(self, city: str):

        weather_api_url = "https://api.openweathermap.org/data/2.5/weather"

        params = {
            "q": city,
            "appid": self.api_key,
            "units": "metric",
            "lang": "tr"
        }

        response = requests.get(weather_api_url, params=params)
        if response.status_code != 200:
            print("Şehir bulunamadı.")
            return None

        data = response.json()

        return Weather(
            city=data["name"],
            temperature=data["main"]["temp"],
            feels_like=data["main"]["feels_like"],
            humidity=data["main"]["humidity"],
            wind_speed=data["wind"]["speed"],
            description=data["weather"][0]["description"]
        )