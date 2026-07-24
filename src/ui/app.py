"""
===============================================================================
AI WEATHER AGENT
-------------------------------------------------------------------------------
Author  : Zeynep Sena Gülmez
Version : 2.0
Framework:
    • Streamlit
    • LangGraph
    • OpenWeatherMap API
    • OpenAI GPT-4.1 Mini

Description:
    Professional AI Weather Assistant
===============================================================================
"""

from __future__ import annotations

import sys
import os
from pathlib import Path
from datetime import datetime
from collections import defaultdict


import streamlit as st
import pandas as pd

# =============================================================================
# PROJECT ROOT
# =============================================================================

ROOT_DIR = Path(__file__).resolve().parents[2]

if str(ROOT_DIR) not in sys.path:
    sys.path.append(str(ROOT_DIR))

# =============================================================================
# PROJECT IMPORTS
# =============================================================================

from src.graph.graph import weather_graph
from src.services.weather_service import WeatherService

# =============================================================================
# SERVICES
# =============================================================================

weather_service = WeatherService()

# =============================================================================
# PAGE CONFIG
# =============================================================================

st.set_page_config(
    page_title="AI Weather Agent",
    page_icon="🌤️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# =============================================================================
# SESSION STATE
# =============================================================================

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "weather_result" not in st.session_state:
    st.session_state.weather_result = None

if "forecast" not in st.session_state:
    st.session_state.forecast = None

if "searched_city" not in st.session_state:
    st.session_state.searched_city = ""

if "last_update" not in st.session_state:
    st.session_state.last_update = None

# =============================================================================
# CUSTOM CSS
# =============================================================================

st.markdown(
"""
<style>

html,
body,
[class*="css"]{

    font-family:Segoe UI;

}

.main{

    background:#F5F7FB;

}

.block-container{

    padding-top:2rem;
    padding-bottom:2rem;

}

.title{

    font-size:42px;

    font-weight:700;

    color:#1F4E79;

}

.subtitle{

    color:#666;

    margin-bottom:25px;

}

.weather-card{

    background:white;

    border-radius:12px;

    padding:16px;

    margin-bottom:12px;

    box-shadow:0 3px 10px rgba(0,0,0,.05);

    border:1px solid #ECECEC;

}

.metric-card{

    background:#F9FAFC;

    border-radius:10px;

    padding:10px;

    text-align:center;

    border:1px solid #E8E8E8;

}

.metric-title{

    font-size:12px;

    color:#777;

}

.metric-value{

    font-size:22px;

    font-weight:700;

    color:#1565C0;

}

.chat-user{

    background:#E3F2FD;

    padding:16px;

    border-radius:15px;

    margin-top:10px;

}

.chat-ai{

    background:#F5F5F5;

    padding:16px;

    border-radius:15px;

    margin-top:10px;

}

.forecast-card{

    background:white;

    border-radius:10px;

    padding:10px;

    text-align:center;

    border:1px solid #ECECEC;

}
.weather-card h2{

    margin:0;

    font-size:28px;

    font-weight:700;

}
.footer{
    
    text-align:center;

    color:#666;

    font-size:14px;

    padding:20px 0;

    margin-top:30px;

}

</style>
""",
unsafe_allow_html=True,
)

# =============================================================================
# HEADER
# =============================================================================

st.markdown(
"""
<div class="title">
🌤 AI Weather Agent
</div>

<div class="subtitle">
Powered by LangGraph • OpenWeatherMap • OpenAI
</div>
""",
unsafe_allow_html=True,
)

# =============================================================================
# SIDEBAR
# =============================================================================

with st.sidebar:

    st.title("🌦️ AI Weather")

    st.markdown("---")

    st.markdown("---")

    st.subheader("📍 Hızlı Şehir Seç")

    example_city = st.selectbox(

        "Şehir",

        [

            "",

            "İstanbul",

            "Ankara",

            "İzmir",

            "Bursa",

            "Antalya",

            "Trabzon",

            "Eskişehir",

            "Samsun",

            "Konya",

            "Gaziantep"

        ]

    )

    st.markdown("---")

    if st.button(
        "🗑 Yeni Sohbet",
        use_container_width=True,
    ):

        st.session_state.chat_history = []

        st.session_state.weather_result = None

        st.session_state.forecast = None

        st.session_state.searched_city = ""

        st.rerun()

    st.markdown("---")

    st.caption(
        "Son Güncelleme"
    )

    st.info(
        datetime.now().strftime("%d.%m.%Y %H:%M")
    )

# =============================================================================
# HELPER FUNCTIONS
# =============================================================================

def get_weather_icon(description: str) -> str:
    """
    Hava durumuna göre emoji döndürür.
    """

    description = description.lower()

    if "açık" in description:
        return "☀️"

    if "bulut" in description:
        return "☁️"

    if "parçalı" in description:
        return "⛅"

    if "yağmur" in description:
        return "🌧️"

    if "kar" in description:
        return "❄️"

    if "fırtına" in description:
        return "⛈️"

    if "sis" in description:
        return "🌫️"

    return "🌤️"


def format_forecast_data(forecast_list):
    """
    3 saatlik forecast verisini günlük özet haline getirir.
    """

    if forecast_list is None:
        return []

    daily = defaultdict(list)

    for item in forecast_list:

        date = item["dt_txt"].split(" ")[0]

        daily[date].append(item)

    result = []

    for date, values in daily.items():

        date_obj = datetime.strptime(date, "%Y-%m-%d")

        TURKISH_DAYS = {
            "Monday": "Pazartesi",
            "Tuesday": "Salı",
            "Wednesday": "Çarşamba",
            "Thursday": "Perşembe",
            "Friday": "Cuma",
            "Saturday": "Cumartesi",
            "Sunday": "Pazar",
        }

        day_name = TURKISH_DAYS[date_obj.strftime("%A")]

        temps = [v["main"]["temp"] for v in values]

        descriptions = [
            v["weather"][0]["description"]
            for v in values
            
        ]

        result.append(
            {
                "day": day_name,
                "temp": round(sum(temps) / len(temps), 1),
                "description": descriptions[0],
            }
        )

    return result[:5]


# =============================================================================
# SEARCH AREA
# =============================================================================

st.markdown("## 🔍 Hava Durumu Sorgula")

with st.form("weather_form"):

    col1, col2 = st.columns([5, 1])

    with col1:

        city = st.text_input(
            "Şehir",
            value=example_city,
            placeholder="Örneğin İstanbul",
            label_visibility="collapsed",
        )

    with col2:

        st.write("")  # Butonu input ile hizalamak için

        search = st.form_submit_button(
            "🔍 Ara",
            use_container_width=True,
        )

# =============================================================================
# SEARCH
# =============================================================================

if search:

    city = city.strip()

    if city == "":

        st.warning("Lütfen şehir adı giriniz.")

    else:

        with st.spinner("🌍 Hava durumu analiz ediliyor..."):

            try:

                graph_state = {

                    "city": city,

                    "weather": None,

                    "advice": "",

                    "vacation_recommendations": [],

                    "chat_history": st.session_state.chat_history,

                }

                result = weather_graph.invoke(graph_state)

                forecast = weather_service.get_forecast(city)

                st.session_state.weather_result = result

                st.session_state.forecast = forecast

                st.session_state.chat_history = result["chat_history"]

                st.session_state.searched_city = city

                st.session_state.last_update = datetime.now()

            except Exception as e:

                st.error(
                    f"Bir hata oluştu.\n\n{e}"
                )

# =============================================================================
# RESULT
# =============================================================================

result = st.session_state.weather_result
forecast = st.session_state.forecast

if result is not None:

    weather = result["weather"]

    advice = result["advice"]

    vacation_recommendations = result.get(
        "vacation_recommendations",
        []
    )
    
    icon = get_weather_icon(
        weather.description
    )

    st.write("")

    st.markdown(
    f"""
<div class="weather-card" style="text-align:center;">

<div style="font-size:48px;">
{icon}
</div>

<h2 style="margin:5px 0;">
{weather.city}
</h2>

<div style="
font-size:42px;
font-weight:bold;
color:#1565C0;
">

{weather.temperature:.1f}°C

</div>

<div style="
font-size:18px;
color:#666;
margin-top:6px;
">

{weather.description.title()}

</div>

</div>
""",
    unsafe_allow_html=True,
)

    # =============================================================================
    # WEATHER DASHBOARD
    # =============================================================================


    col1, col2, col3, col4 = st.columns(4)

    with col1:

        st.markdown(
            f"""
<div class="metric-card">

<div class="metric-title">

🌡️ Sıcaklık

</div>

<div class="metric-value">

{weather.temperature:.1f}°C

</div>

</div>
""",
            unsafe_allow_html=True,
        )

    with col2:

        st.markdown(
            f"""
<div class="metric-card">

<div class="metric-title">

🤗 Hissedilen

</div>

<div class="metric-value">

{weather.feels_like:.1f}°C

</div>

</div>
""",
            unsafe_allow_html=True,
        )

    with col3:

        st.markdown(
            f"""
<div class="metric-card">

<div class="metric-title">

💧 Nem

</div>

<div class="metric-value">

%{weather.humidity}

</div>

</div>
""",
            unsafe_allow_html=True,
        )

    with col4:

        st.markdown(
            f"""
<div class="metric-card">

<div class="metric-title">

💨 Rüzgar

</div>

<div class="metric-value">

{weather.wind_speed:.1f} m/s

</div>

</div>
""",
            unsafe_allow_html=True,
        )

    st.write("")
 
    summary = []

    if weather.temperature >= 30:
        summary.append("🔥 Bugün oldukça sıcak.")

    elif weather.temperature >= 20:
        summary.append("😎 Hava dışarı çıkmak için uygun.")

    elif weather.temperature >= 10:
        summary.append("🧥 İnce bir ceket alabilirsin.")

    else:
        summary.append("🥶 Kalın giyinmen önerilir.")

    if weather.wind_speed >= 10:
        summary.append("💨 Kuvvetli rüzgar bekleniyor.")

    if weather.humidity >= 80:
        summary.append("💧 Nem oranı yüksek.")

    st.markdown(
        f"""
<div class="weather-card">

<h3>📌 Hızlı Özet</h3>

{"<br>".join(summary)}

</div>
""",
    unsafe_allow_html=True,
)
    
        # =============================================================================
    # 5 DAY FORECAST
    # =============================================================================

    st.write("")

    st.markdown(
        "## 📅 5 Günlük Hava Tahmini"
    )

    daily_forecast = format_forecast_data(
        forecast
    )

    if daily_forecast:

        columns = st.columns(
            len(daily_forecast)
        )

        for col, day in zip(
            columns,
            daily_forecast
        ):

            with col:

                emoji = get_weather_icon(
                    day["description"]
                )

                st.markdown(
                    f"""
<div class="forecast-card">

<h3>{emoji}</h3>

<b>{day["day"]}</b>

<br><br>

🌡️ {day["temp"]}°C

<br><br>

{day["description"].title()}

</div>
""",
                    unsafe_allow_html=True
                )
            

       # =============================================================================
    # AI ADVICE
    # =============================================================================

    st.write("")

    st.markdown("## 🤖 AI Weather Assistant")

    st.markdown(
        f"""
<div class="weather-card">

{advice}

</div>
""",
        unsafe_allow_html=True,
    )


       # =============================================================================
    # VACATION RECOMMENDATIONS
    # =============================================================================

    st.write("")

    if vacation_recommendations:

        st.markdown(
            "## 🏖️ Hava Durumuna Göre Tatil Önerileri"
        )

        vacation_columns = st.columns(
            len(vacation_recommendations)
        )

        for col, recommendation in zip(
            vacation_columns,
            vacation_recommendations
        ):

            with col:

                st.markdown(
                    f"""
<div class="forecast-card">

<h3>🏖️ {recommendation["type"]}</h3>

<h4>📍 {recommendation["destination"]}</h4>

<p>
🌤️ <b>Hava Durumu:</b>
{recommendation["weather_match"]}
</p>

<p>
🎯 <b>Önerilen Aktiviteler:</b>
{recommendation["activities"]}
</p>

<hr>

<p>
💡 <b>Neden öneriliyor?</b>
</p>

<p>
{recommendation["reason"]}
</p>

</div>
""",
                    unsafe_allow_html=True,
                )

    # =============================================================================
    # TEMPERATURE CHART
    # =============================================================================

    st.write("")

    st.markdown("## 📈 Sıcaklık Değişimi")

    if forecast:

        today = datetime.now().strftime("%Y-%m-%d")

        today_forecast = [
            item
            for item in forecast
            if item["dt_txt"].startswith(today)
        ]

        if today_forecast:

            chart_data = []

            for item in today_forecast:

                saat = item["dt_txt"].split()[1][:5]

                sicaklik = item["main"]["temp"]

                chart_data.append(
                    {
                        "Saat": saat,
                        "Sıcaklık": sicaklik
                    }
                )

            chart_df = pd.DataFrame(chart_data)

            st.line_chart(
                chart_df.set_index("Saat")["Sıcaklık"]
            )

        else:

            st.info(
                "Bugün için saatlik sıcaklık verisi bulunamadı."
            )

    # =============================================================================
    # CHAT HISTORY
    # =============================================================================

    st.write("")
if result and result.get("chat_history"):
    st.markdown("## 💬 Sohbet Geçmişi")

    chat_history = st.session_state.get(
        "chat_history",
        []
    )

    if chat_history:

        for message in chat_history:

            if message["role"] == "user":

                st.markdown(
                    f"""
<div class="chat-user">

👤 <b>Sen</b>

<br><br>

{message['content']}

</div>
""",
                    unsafe_allow_html=True,
                )

            else:

                st.markdown(
                    f"""
<div class="chat-ai">

🤖 <b>AI Weather Agent</b>

<br><br>

{message['content']}

</div>
""",
                    unsafe_allow_html=True,
                )

    else:

        st.info("Henüz bir sohbet geçmişi bulunmuyor.")
# =============================================================================
# FOOTER
# =============================================================================

st.markdown("---")

st.markdown(
    f"""
<div class="footer">

AI Weather Agent Platform

<br><br>

Powered by

<b>LangGraph</b> •
<b>OpenWeatherMap</b> •
<b>OpenAI GPT-4.1 Mini</b> •
<b>Streamlit</b>

<br><br>

© {datetime.now().year}

Zeynep Sena Gülmez

</div>
""",
    unsafe_allow_html=True,
)