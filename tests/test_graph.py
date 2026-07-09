from unittest.mock import patch

from src.graph.graph import weather_graph


@patch("src.graph.nodes.ai_service.generate_weather_advice")
def test_weather_graph(mock_advice):

    mock_advice.return_value = "Bugün hava güzel."

    result = weather_graph.invoke({
        "city": "İstanbul",
        "weather": None,
        "advice": ""
    })

    assert result["weather"] is not None
    assert result["weather"].city == "İstanbul"
    assert result["advice"] == "Bugün hava güzel."