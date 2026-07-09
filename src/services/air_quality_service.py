import os
import requests

from dotenv import load_dotenv


class AirQualityService:

    def __init__(self):
        load_dotenv()
        self.api_key = os.getenv("OPENWEATHER_API_KEY")

    def get_air_quality(self, lat: float, lon: float):

        url = "https://api.openweathermap.org/data/2.5/air_pollution"

        params = {
            "lat": lat,
            "lon": lon,
            "appid": self.api_key
        }

        response = requests.get(url, params=params)

        if response.status_code != 200:
            return "Bilinmiyor"

        data = response.json()

        aqi = data["list"][0]["main"]["aqi"]

        quality = {
            1: "🟢 Çok İyi",
            2: "🟢 İyi",
            3: "🟡 Orta",
            4: "🟠 Kötü",
            5: "🔴 Çok Kötü"
        }

        return quality.get(aqi, "Bilinmiyor")