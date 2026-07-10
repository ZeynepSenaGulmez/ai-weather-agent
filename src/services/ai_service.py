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
        
    def generate_weather_advice(self, weather, chat_history=None): 
        if chat_history:
            history_text = "\n".join(
                f"{m['role']}: {m['content']}" for m in chat_history
            )
        else:
            history_text = "Henüz önceki bir konuşma yok."

        prompt = ChatPromptTemplate.from_template( 
            """ 
Sen samimi ve yardımsever bir hava durumu asistanısın.
Kullanıcıyla önceki konuşmaları hatırlıyorsun ve gerektiğinde onlara atıfta bulunabiliyorsun.
Kullanıcıya kısa, doğal ve anlaşılır cevap ver. 
3-5 cümleyi geçme. 

Önceki konuşma geçmişi:
{history}

Şimdi kullanıcı yeni bir sorgu yaptı:
Şehir: {city} 
Sıcaklık: {temperature}°C 
Hissedilen: {feels_like}°C 
Nem: %{humidity} 
Rüzgar: {wind_speed} m/s 
Hava Durumu: {description} 

Eğer önceki konuşmada başka bir şehir sorulmuşsa, kısaca karşılaştırma yapabilir ya da atıfta bulunabilirsin.
            """ 
        ) 
        
        chain = prompt | self.llm 

        try:
            response = chain.invoke({ 
                "history": history_text,
                "city": weather.city, 
                "temperature": weather.temperature, 
                "feels_like": weather.feels_like, 
                "humidity": weather.humidity, 
                "wind_speed": weather.wind_speed, 
                "description": weather.description 
            }) 
            return response.content
        except Exception as e:
            return "AI önerisi şu anda alınamıyor. (Lütfen daha sonra tekrar deneyin.)"
    