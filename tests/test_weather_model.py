from src.models.weather import Weather


def test_weather_model():

    weather = Weather(
        city="İstanbul",
        temperature=25.0,
        feels_like=26.0,
        humidity=60,
        wind_speed=3.5,
        description="Açık"
    )

    assert weather.city == "İstanbul"
    assert weather.temperature == 25.0
    assert weather.feels_like == 26.0
    assert weather.humidity == 60
    assert weather.wind_speed == 3.5
    assert weather.description == "Açık"