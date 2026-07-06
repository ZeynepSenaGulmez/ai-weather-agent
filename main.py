from src.services.weather_service import WeatherService
from src.services.ai_service import AIService


def print_weather(weather):
    print(f"\n📍 Şehir: {weather.city}")
    print(f"🌡️ Sıcaklık: {weather.temperature}°C")
    print(f"🤗 Hissedilen: {weather.feels_like}°C")
    print(f"💧 Nem: %{weather.humidity}")
    print(f"💨 Rüzgar: {weather.wind_speed} m/s")
    print(f"☁️ Durum: {weather.description}")


def main():
    service = WeatherService()
    ai_service = AIService()

    print("=" * 40)
    print("🌤️      AI WEATHER AGENT")
    print("=" * 40)
    print("Merhaba! 👋")
    print("Hangi şehrin hava durumunu öğrenmek istersiniz?\n")

    while True:

        city = input("Şehir adı: ")
        city = city.strip()

        if not city:
            print("⚠️ Lütfen bir şehir adı girin.\n")
            continue

        weather = service.get_weather(city)

        if not weather:
            print("Lütfen geçerli bir şehir adı girin.\n")
            continue

        print_weather(weather)

        try:
            advice = ai_service.generate_weather_advice(weather)

            print("\n🤖 Weather Agent")
            print(advice)

        except Exception as e:
            print("\n🤖 AI servisine şu anda ulaşılamıyor.")
            print(e)

        answer = input("\nBaşka bir şehir sorgulamak ister misiniz? (E/H): ")

        if answer.upper() == "H":
            print("\n👋 AI Weather Agent'ı kullandığınız için teşekkür ederiz.")
            print("Tekrar görüşmek üzere!")
            break


if __name__ == "__main__":
    main()