from src.graph.state import WeatherState


def test_weather_state():

    state = WeatherState(
        city="İstanbul",
        weather=None,
        advice=""
    )

    assert state["city"] == "İstanbul"
    assert state["weather"] is None
    assert state["advice"] == ""