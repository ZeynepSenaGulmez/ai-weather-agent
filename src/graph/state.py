from typing import TypedDict
from src.models.weather import Weather

class WeatherState(TypedDict):
    city: str
    weather: Weather | None
    advice: str
    vacation_recommendations: list[dict]
    chat_history: list[dict]