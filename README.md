# Chatbot Layanan Kursus (IndoBERT)

Klasifikasi intent dengan IndoBERT, normalisasi slang, aturan fallback, dan dialogue state tracking, disajikan lewat FastAPI.

## Menjalankan
1. Salin `answer.json` ke `app/pipeline/`.
2. `python -m venv .venv` lalu aktifkan.
3. `pip install -r requirements.txt`
4. `uvicorn app.main:app --reload`
5. Buka http://127.0.0.1:8000

Model diunduh otomatis saat pertama kali dijalankan. Ganti lewat variabel `MODEL_PATH`.
