from src.services.weather_service import WeatherService
from src.services.ai_service import AIService
from src.services.vacation_service import VacationService


weather_service = WeatherService()
ai_service = AIService()
vacation_service = VacationService()


def weather_node(state):

    weather = weather_service.get_weather(
        state["city"]
    )

    return {
        **state,
        "weather": weather
    }


def advice_node(state):

    chat_history = state.get(
        "chat_history",
        []
    )

    advice = ai_service.generate_weather_advice(
        state["weather"],
        chat_history
    )

    new_history = chat_history + [
        {
            "role": "user",
            "content": f"{state['city']} için hava durumu sordu."
        },
        {
            "role": "assistant",
            "content": advice
        }
    ]

    return {
        **state,
        "advice": advice,
        "chat_history": new_history
    }


def vacation_node(state):

    weather = state["weather"]

    recommendations = vacation_service.get_recommendations(
        weather
    )

    return {
        "city": state["city"],
        "weather": weather,
        "advice": state["advice"],
        "vacation_recommendations": recommendations,
        "chat_history": state["chat_history"]
    }