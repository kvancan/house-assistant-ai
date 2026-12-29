# House Assistant AI

Streamlit, SQLite ve Ollama ile çalışan yerel ev asistanı prototipi.

## Özellikler

- Tarihli ev görevleri ekleme ve tamamlandı işaretleme
- Salon ışığı, mutfak ışığı ve klima için simüle durumlar
- Ollama ile görevler ve cihaz durumları hakkında Türkçe soru sorma

Cihazlar simülasyondur. Fiziksel cihaz bağlantısı ve otomatik kontrol bulunmaz.

## Windows kurulumu

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
ollama pull qwen2.5:3b
ollama serve
```

Ollama zaten çalışıyorsa tekrar başlatmayın. Başka bir terminalde

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Model ve Ollama adresi arayüzden değiştirilebilir. AI sorusu gönderildiğinde görevler ve cihaz durumları yapılandırılan adrese iletilir. Yalnızca güvendiğiniz adresleri kullanın.

## Test

```powershell
.\.venv\Scripts\python.exe -m unittest discover -v
```
