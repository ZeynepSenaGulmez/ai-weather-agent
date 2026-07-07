from langchain.tools import tool

from src.services.weather_service import WeatherService

service = WeatherService()


@tool
def get_weather(city: str) -> str:
    """
    Verilen şehrin hava durumunu getirir.
    """

    weather = service.get_weather(city)

    if not weather:
        return "Şehir bulunamadı."

    return (
        f"""
Şehir: {weather.city}
Sıcaklık: {weather.temperature}°C
Hissedilen: {weather.feels_like}°C
Nem: %{weather.humidity}
Rüzgar: {weather.wind_speed} m/s
Durum: {weather.description}
"""
    )