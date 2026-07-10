import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from datetime import datetime

import streamlit as st

from src.graph.graph import weather_graph
from src.services.weather_service import WeatherService

st.set_page_config(
    page_title="AI Weather Agent",
    page_icon="🌤️",
    layout="centered"
)

# CSS
st.markdown("""
<style>

.main {
    background-color: #F8FAFC;
}

.weather-card{
    background:white;
    padding:25px;
    border-radius:15px;
    box-shadow:0px 5px 15px rgba(0,0,0,.10);
}

</style>
""", unsafe_allow_html=True)

st.title("🌤️ AI Weather Agent")
st.caption("OpenWeather • LangGraph • Streamlit • OpenAI")

st.divider()

GUNLER_TR = ["Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma", "Cumartesi", "Pazar"]


def gun_adi(date_str):
    dt = datetime.strptime(date_str, "%Y-%m-%d")
    return GUNLER_TR[dt.weekday()]


weather_service = WeatherService()

# chat_history: AI'a bağlam olarak geçilen kısa geçmiş (görünmez)
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# turns: ekranda gösterilecek tam sohbet kayıtları
if "turns" not in st.session_state:
    st.session_state.turns = []


def render_weather_content(turn):
    weather = turn["weather"]
    forecast = turn["forecast"]
    advice = turn["advice"]

    if weather is None:
        st.error("Şehir bulunamadı.")
        return

    st.markdown(f"""
<div class="weather-card">

<h2>📍 {weather.city}</h2>

🌡️ <b>Sıcaklık:</b> {weather.temperature} °C<br><br>

🤗 <b>Hissedilen:</b> {weather.feels_like} °C<br><br>

💧 <b>Nem:</b> %{weather.humidity}<br><br>

💨 <b>Rüzgar:</b> {weather.wind_speed} m/s<br><br>

☁️ <b>Durum:</b> {weather.description}

</div>
""", unsafe_allow_html=True)

    if forecast:
        st.divider()
        st.subheader("📅 Önümüzdeki Günler")

        shown_dates = set()

        for item in forecast:
            dt = item["dt_txt"]

            if "12:00:00" not in dt:
                continue

            date = dt.split()[0]

            if date in shown_dates:
                continue

            shown_dates.add(date)

            temp = item["main"]["temp"]
            desc = item["weather"][0]["description"]

            st.write(f"📅 {gun_adi(date)} — 🌡️ {temp:.1f}°C — ☁️ {desc}")

        st.divider()
        st.subheader("💡 Hızlı Öneriler")

        if weather.temperature < 10:
            st.info("🧥 Kalın kıyafet giymen önerilir.")
        elif weather.temperature < 20:
            st.info("🧥 İnce bir ceket alabilirsin.")
        else:
            st.info("👕 Hafif kıyafetler tercih edebilirsin.")

        if "rain" in weather.description.lower():
            st.warning("☔ Şemsiyeni unutma!")

        if weather.wind_speed > 10:
            st.warning("💨 Bugün rüzgar oldukça kuvvetli.")

        if weather.humidity > 80:
            st.warning("💧 Nem oranı oldukça yüksek.")

    st.divider()
    st.subheader("🤖 AI Weather Advisor")

    if advice:
        st.success(advice)
    else:
        st.info("AI önerisi şu anda üretilemedi.")


# Önceki sohbet turlarını ekrana bas
for turn in st.session_state.turns:
    with st.chat_message("user"):
        st.write(turn["city"])
    with st.chat_message("assistant"):
        render_weather_content(turn)

# Yeni mesaj kutusu
city = st.chat_input("Bir şehir yaz... (Örn: İstanbul)")

if city:
    with st.chat_message("user"):
        st.write(city)

    with st.chat_message("assistant"):
        with st.spinner("🌤️ Hava durumu getiriliyor..."):
            result = weather_graph.invoke({
                "city": city,
                "weather": None,
                "advice": "",
                "chat_history": st.session_state.chat_history
            })

        weather = result["weather"]
        st.session_state.chat_history = result["chat_history"]

        forecast = weather_service.get_forecast(weather.city) if weather else None

        turn = {
            "city": city,
            "weather": weather,
            "forecast": forecast,
            "advice": result["advice"]
        }

        render_weather_content(turn)
        st.session_state.turns.append(turn)