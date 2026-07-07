import os

from dotenv import load_dotenv

from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI

from src.tools.weather_tool import get_weather


load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.0-flash",
    google_api_key=os.getenv("GEMINI_API_KEY"),
    temperature=0.7
)

weather_agent = create_agent(
    model=llm,
    tools=[get_weather],
    system_prompt="""
Sen yardımsever bir hava durumu asistanısın.

Kullanıcı şehir sorduğunda get_weather tool'unu kullan.

Daha sonra kısa ve samimi tavsiyeler ver.
"""
)