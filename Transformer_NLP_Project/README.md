# TransfoMind — Transformer NLP Sentiment Analyzer

A ready-to-run full-stack NLP project:
- **Frontend:** HTML, CSS, JavaScript (responsive dashboard)
- **Backend:** Python + FastAPI
- **Transformer model:** DistilBERT fine-tuned on the SST-2 sentiment dataset
- **Inference:** Hugging Face Transformers pipeline; uses CUDA if available, otherwise CPU

## Run on Windows

1. Install **Python 3.10 or 3.11 (64-bit)** and enable **Add Python to PATH** during installation.
2. Extract the ZIP file.
3. Double-click **`run.bat`**.
4. Wait while dependencies install. On the first model run, the pretrained model is downloaded from Hugging Face.
5. Open **http://127.0.0.1:8000** in your browser.
6. Keep the terminal window open while using the app. Press `Ctrl+C` in that window to stop it.

## API endpoints

- `GET /api/health` — API status
- `POST /api/analyze` — sentiment prediction

Example request:
```json
{"text":"I really enjoyed this experience!"}
```

Example response:
```json
{
  "sentiment": "Positive",
  "label": "POSITIVE",
  "confidence": 99.8,
  "model": "distilbert/distilbert-base-uncased-finetuned-sst-2-english",
  "text": "I really enjoyed this experience!"
}
```

Interactive API documentation: **http://127.0.0.1:8000/docs**

## Notes

- Internet is required on first setup to install Python packages and download the model weights. After the model is cached, model inference can run offline (provided dependencies are installed).
- This pretrained model is designed for English positive/negative sentiment classification. It is not a 3-class neutral classifier and may not perform reliably on sarcasm, mixed sentiment, or other languages.
- The first prediction may take longer because the model is loading into memory.
- If Windows reports that Python is not found, reinstall Python and select **Add Python to PATH**.
- For a CPU-only machine, model inference may be slower. No GPU is required.
