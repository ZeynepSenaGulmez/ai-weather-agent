from src.services.weather_service import WeatherService
from src.services.ai_service import AIService

weather_service = WeatherService()
ai_service = AIService()


def weather_node(state):

    weather = weather_service.get_weather(state["city"])

    return {
        **state,
        "weather": weather
    }


def advice_node(state):

    return {
        **state,
        "advice": "AI önerisi geçici olarak devre dışı."
    }