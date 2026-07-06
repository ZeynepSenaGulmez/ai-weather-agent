import os

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate


class AIService:

    def __init__(self):
        load_dotenv()

        self.llm = ChatGoogleGenerativeAI(
            model="gemini-2.0-flash",
            google_api_key=os.getenv("GEMINI_API_KEY"),
            temperature=0.7
        )

    def generate_weather_advice(self, weather):

        prompt = ChatPromptTemplate.from_template("""
Sen samimi ve yardımsever bir hava durumu asistanısın.

Kullanıcıya kısa, doğal ve anlaşılır cevap ver.
3-5 cümleyi geçme.

Şehir: {city}
Sıcaklık: {temperature}°C
Hissedilen: {feels_like}°C
Nem: %{humidity}
Rüzgar: {wind_speed} m/s
Hava Durumu: {description}
""")

        chain = prompt | self.llm

        response = chain.invoke({
            "city": weather.city,
            "temperature": weather.temperature,
            "feels_like": weather.feels_like,
            "humidity": weather.humidity,
            "wind_speed": weather.wind_speed,
            "description": weather.description
        })

        return response.content