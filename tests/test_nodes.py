from src.graph.nodes import weather_node


def test_weather_node():

    state = {
        "city": "İstanbul",
        "weather": None,
        "advice": ""
    }

    result = weather_node(state)

    assert result["weather"] is not None
    assert result["weather"].city == "İstanbul"