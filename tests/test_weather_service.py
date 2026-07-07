from src.services.weather_service import WeatherService


def test_weather_service_creation():
    service = WeatherService()

    assert service is not None