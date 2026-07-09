import os

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate


class AIService:

    def __init__(self):
        load_dotenv()

        self.llm = ChatOpenAI(
            model="gpt-4.1-mini",
            api_key=os.getenv("OPENAI_API_KEY"),
            temperature=0.7
        )

    def generate_weather_advice(self, weather):

        print("1- AI fonksiyonuna girildi")

        prompt = ChatPromptTemplate.from_template("""
Sen samimi ve yardımsever bir hava durumu asistanısın.

Şehir: {city}
Sıcaklık: {temperature}
Hissedilen: {feels_like}
Nem: {humidity}
Rüzgar: {wind_speed}
Durum: {description}
""")

        print("2- Prompt oluşturuldu")

        chain = prompt | self.llm

        print("3- Chain oluşturuldu")

        try:
            response = chain.invoke({
                "city": weather.city,
                "temperature": weather.temperature,
                "feels_like": weather.feels_like,
                "humidity": weather.humidity,
                "wind_speed": weather.wind_speed,
                "description": weather.description
            })

            print("4- OpenAI cevap verdi")

            return response.content

        except Exception as e:
            print("HATA:", e)
            raise