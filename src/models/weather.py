from dataclasses import dataclass


@dataclass
class Weather:
    city: str
    temperature: float
    feels_like: float
    humidity: int
    wind_speed: float
    description: str
    lat: float
    lon: float

