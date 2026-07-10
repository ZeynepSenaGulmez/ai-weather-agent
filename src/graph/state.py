from typing import TypedDict
from src.models.weather import Weather

class WeatherState(TypedDict):
    city: str
    weather: Weather | None
    advice: str
    chat_history: list[dict]