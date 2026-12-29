# Chatbot Layanan Kursus (IndoBERT)

Chatbot berbahasa Indonesia untuk menjawab pertanyaan seputar kursus coding, desain, bahasa Inggris, dan matematika menggunakan IndoBERT. 

## Fitur
- Klasifikasi 19 intent dengan IndoBERT hasil fine-tuning
- Normalisasi kata tidak baku (misalnya brp menjadi berapa)
- Aturan fallback dan kata kunci
- Dialogue state tracking sederhana untuk lanjutan pertanyaan biaya
- Panel yang menampilkan hasil normalisasi, tebakan model, confidence, dan intent akhir

## Model dan Data
- Model dasar: indobenchmark/indobert-base-p1
- Model hasil fine-tuning: pixelbitter/indobert7030
- Data: sekitar 1.500 pertanyaan dari komentar media sosial penyedia kursus
Split latih-validasi 70:30, dengan data uji terpisah (190 kalimat, 10 per intent)
- Pembagian Data : 
--- Data Validation : 411
--- Data Uji : 190
--- Data Latih : 957

## Hasil Evaluasi Model
1. Akurasi Data Validasi : 89%
2. Akurasi Data Uji : 90%

## Keterbatasan 
- Chatbot masih menggunakan bahasa Indonesia
- Sapaan, teks sangat pendek, dan typo berat belum ditangani dengan baik
- Masih ada kekeliruan antara intent kursuscoding dan info_coding dikarenakan kalimat mereka hampir sama 

## Cara Menggunakan Bot
1. Salin `answer.json` ke `app/pipeline/`.
2. `python -m venv .venv` 
3. `pip install -r requirements.txt`
4. `uvicorn app.main:app --reload`
5. Buka http://127.0.0.1:8000

Model diunduh otomatis saat pertama kali dijalankan. Ganti lewat variabel `MODEL_PATH`.
