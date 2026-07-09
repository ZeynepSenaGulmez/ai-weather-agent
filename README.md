# 🌤️ AI Weather Agent

OpenWeather, LangGraph ve OpenAI kullanılarak geliştirilmiş, Streamlit tabanlı akıllı bir hava durumu asistanı. Şehir adını yazdığınızda güncel hava durumunu, önümüzdeki günlerin tahminini ve yapay zekâ destekli giyim/hazırlık önerilerini gösterir.

## ✨ Özellikler

- 📍 Şehir bazlı anlık hava durumu sorgulama
- 📅 Önümüzdeki günler için hava tahmini
- 💡 Sıcaklık, nem, rüzgar durumuna göre hızlı öneriler
- 🤖 OpenAI destekli kişiselleştirilmiş hava durumu tavsiyeleri
- ⏳ Hava kalitesi entegrasyonu (geliştirme aşamasında)

## 🛠️ Kullanılan Teknolojiler

- **Streamlit** – arayüz
- **LangGraph** – agent akışı yönetimi
- **OpenWeather API** – hava durumu ve tahmin verisi
- **OpenAI API** – akıllı öneri üretimi

## 📁 Proje Yapısı

```
weather-agent-platform/
├── src/
│   ├── agents/          # LangGraph agent tanımları
│   ├── graph/           # Graph, node ve state tanımları
│   ├── models/          # Veri modelleri (örn. Weather)
│   ├── services/        # Dış servis entegrasyonları (hava durumu, hava kalitesi, AI)
│   ├── tools/           # Agent araçları
│   └── ui/              # Streamlit arayüzü (app.py)
├── tests/               # Testler
├── requirements.txt
├── .env.example
└── README.md
```

## 🚀 Kurulum

### 1. Depoyu klonlayın

```bash
git clone https://github.com/ZeynepSenaGulmez/ai-weather-agent.git
cd ai-weather-agent
```

### 2. Sanal ortam oluşturun

```bash
python -m venv .venv
```

Windows:
```bash
.venv\Scripts\activate
```

macOS/Linux:
```bash
source .venv/bin/activate
```

### 3. Bağımlılıkları yükleyin

```bash
pip install -r requirements.txt
```

### 4. API anahtarlarını tanımlayın

`.env.example` dosyasını kopyalayıp `.env` olarak yeniden adlandırın, ardından kendi API anahtarlarınızı girin:
Windows: copy .env.example .env 
macOS/Linux: cp .env.example .env

```bash
cp .env.example .env
```

`.env` içeriği:
```
OPENWEATHER_API_KEY=kendi_openweather_keyin
OPENAI_API_KEY=kendi_openai_keyin
```

- OpenWeather API anahtarı için: https://openweathermap.org/api
- OpenAI API anahtarı için: https://platform.openai.com/api-keys

### 5. Uygulamayı çalıştırın

```bash
streamlit run src/ui/app.py
```

Uygulama varsayılan olarak `http://localhost:8501` adresinde açılır.

## 📝 Notlar

- `.env` dosyanızı asla paylaşmayın veya repoya eklemeyin (`.gitignore` içinde zaten hariç tutulmuştur).
- API anahtarlarınızın kullanım limitlerini ilgili sağlayıcıların panelinden takip edebilirsiniz.
