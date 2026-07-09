import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))
import streamlit as st

from src.graph.graph import weather_graph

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

.stButton > button{
    width:100%;
    height:50px;
    border-radius:12px;
    font-size:18px;
    font-weight:bold;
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

city = st.text_input(
    "📍 Şehir Adı",
    placeholder="Örn: İstanbul"
)

if st.button("🌤️ Hava Durumunu Getir"):

    if not city:
        st.warning("Lütfen bir şehir adı giriniz.")
        st.stop()

    with st.spinner("🌤️ Hava durumu getiriliyor..."):
        result = weather_graph.invoke({
            "city": city,
            "weather": None,
            "advice": ""
        })

    weather = result["weather"]
    from src.services.weather_service import WeatherService

    if weather is None:
        st.error("Şehir bulunamadı.")
        st.stop()

    weather_service = WeatherService()
    forecast = weather_service.get_forecast(weather.city)

    st.success("Sorgu tamamlandı ✅")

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

    st.divider()
    st.subheader("📅 Önümüzdeki Günler")

    if forecast:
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

            st.write(f"📅 {date} — 🌡️ {temp:.1f}°C — ☁️ {desc}")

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

        if result["advice"]:
            st.success(result["advice"])
        else:
            st.info("AI önerisi şu anda üretilemedi.")
