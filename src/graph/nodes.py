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

    advice = ai_service.generate_weather_advice(state["weather"])

    return {
        **state,
        "advice": advice
    }