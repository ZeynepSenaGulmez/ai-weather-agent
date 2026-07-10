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
    chat_history = state.get("chat_history", [])

    advice = ai_service.generate_weather_advice(state["weather"], chat_history)

    new_history = chat_history + [
        {"role": "user", "content": f"{state['city']} için hava durumu sordu."},
        {"role": "assistant", "content": advice}
    ]

    return {
        **state,
        "advice": advice,
        "chat_history": new_history
    }