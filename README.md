# 💬 DORA Compliance Bot (Streamlit)

Ein KI-gestützter Bot, der regulatorische Fragen zur DORA-Verordnung (EU 2022/2554) beantwortet.

## ✅ Funktionen
- Frage-Antwort-System zu DORA
- Quellenverweise auf Artikel und Kapitel
- Upload eigener DORA-Dokumente (PDF)
- Chat-Historie und Feedbackfunktion

## 🚀 So funktioniert’s

### 1. Repository clonen
```bash
git clone https://github.com/dein-nutzername/dora-compliance-bot.git
cd dora-compliance-bot
```

### 2. Python-Umgebung aufsetzen
```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 3. OpenAI API-Key setzen
Unter [https://streamlit.io/cloud](https://streamlit.io/cloud) in den **App Settings** unter **Secrets**:

```
OPENAI_API_KEY = sk-...
```

### 4. App starten (lokal)
```bash
streamlit run main.py
```

### 5. Deployment auf Streamlit Cloud
1. Repository mit GitHub verknüpfen
2. App-Datei: `main.py`
3. Secrets definieren (siehe oben)

Fertig. Die App läuft im Browser.
