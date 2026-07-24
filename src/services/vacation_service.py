from src.models.weather import Weather


class VacationService:

    def get_recommendations(self, weather: Weather):

        temperature = weather.temperature
        description = weather.description.lower()

        # Yağmurlu veya fırtınalı hava
        if (
            "yağmur" in description
            or "fırtına" in description
            or "şimşek" in description
            or "gök gürültüsü" in description
        ):

            return [
                {
                    "destination": "Kapadokya",
                    "reason": (
                        "Yağışlı havalarda açık hava yerine "
                        "kültür ve keşif odaklı bir tatil tercih edilebilir."
                    ),
                    "type": "🎈 Kültür ve Keşif",
                    "weather_match": "🌧️ Yağışlı hava",
                    "activities": "🏛️ Müze • 🏺 Tarihi alanlar • 🍽️ Yerel keşif",
                },
                {
                    "destination": "İstanbul",
                    "reason": (
                        "Müzeler, tarihi yapılar ve kapalı alan aktiviteleri "
                        "için uygun bir seçenek olabilir."
                    ),
                    "type": "🏛️ Kültür Tatili",
                    "weather_match": "🌧️ Yağışlı hava",
                    "activities": "🖼️ Müze • 🏛️ Tarihi yapılar • ☕ Kafeler",
                },
            ]

        # Çok sıcak ve yağışsız hava
        if temperature >= 30:

            return [
                {
                    "destination": "Bodrum",
                    "reason": (
                        "Sıcak ve açık hava deniz tatili için oldukça uygun."
                    ),
                    "type": "🏖️ Deniz Tatili",
                    "weather_match": "☀️ Çok sıcak ve açık hava",
                    "activities": "🏊 Deniz • 🏖️ Plaj • 🌅 Gün batımı",
                },
                {
                    "destination": "Antalya",
                    "reason": (
                        "Yüksek sıcaklık sahil ve deniz aktiviteleri için ideal."
                    ),
                    "type": "🌊 Sahil Tatili",
                    "weather_match": "☀️ Çok sıcak hava",
                    "activities": "🌊 Deniz • 🏖️ Plaj • 🚤 Su aktiviteleri",
                },
            ]

        # Sıcak hava
        if temperature >= 25:

            return [
                {
                    "destination": "Çeşme",
                    "reason": (
                        "Sıcak hava deniz, plaj ve açık hava aktiviteleri "
                        "için uygun."
                    ),
                    "type": "🏝️ Plaj Tatili",
                    "weather_match": "☀️ Sıcak hava",
                    "activities": "🏖️ Plaj • 🌊 Deniz • 🚶 Sahil yürüyüşü",
                },
                {
                    "destination": "Fethiye",
                    "reason": (
                        "Ilıman ve sıcak hava doğa, deniz ve macera aktiviteleri "
                        "için uygun."
                    ),
                    "type": "🚤 Doğa ve Macera",
                    "weather_match": "☀️ Sıcak ve açık hava",
                    "activities": "🚤 Tekne turu • 🥾 Doğa yürüyüşü • 🪂 Macera",
                },
            ]

        # Ilıman hava
        if temperature >= 15:

            return [
                {
                    "destination": "İzmir",
                    "reason": (
                        "Ilıman hava şehir gezileri ve sahil yürüyüşleri "
                        "için uygun."
                    ),
                    "type": "🌆 Şehir ve Sahil",
                    "weather_match": "🌤️ Ilıman hava",
                    "activities": "🚶 Şehir gezisi • 🌊 Sahil yürüyüşü • 🍽️ Gastronomi",
                },
                {
                    "destination": "Safranbolu",
                    "reason": (
                        "Ilıman hava tarihi sokakları ve kültürel alanları "
                        "keşfetmek için uygun."
                    ),
                    "type": "🏘️ Kültür Tatili",
                    "weather_match": "🌤️ Ilıman hava",
                    "activities": "🏘️ Tarihi sokaklar • 📸 Fotoğraf • 🏛️ Kültür",
                },
            ]

        # Soğuk hava
        return [
            {
                "destination": "Uludağ",
                "reason": (
                    "Soğuk hava kış aktiviteleri ve kar tatili "
                    "için uygun olabilir."
                ),
                "type": "🏔️ Kış Tatili",
                "weather_match": "❄️ Soğuk hava",
                "activities": "🎿 Kayak • 🏂 Snowboard • ❄️ Kar aktiviteleri",
            },
            {
                "destination": "Kars",
                "reason": (
                    "Soğuk hava kış manzaraları ve kültürel keşifler "
                    "için farklı bir deneyim sunabilir."
                ),
                "type": "❄️ Kış ve Kültür",
                "weather_match": "❄️ Soğuk hava",
                "activities": "🏰 Tarihi keşif • 📸 Fotoğraf • ❄️ Kış manzaraları",
            },
        ]