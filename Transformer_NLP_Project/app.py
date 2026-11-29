from pathlib import Path
from functools import lru_cache
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from transformers import pipeline
import torch

ROOT = Path(__file__).resolve().parent
app = FastAPI(title="Transformer NLP Sentiment Analyzer", version="1.0.0")
app.mount("/static", StaticFiles(directory=ROOT / "static"), name="static")

MODEL_NAME = "distilbert/distilbert-base-uncased-finetuned-sst-2-english"

@lru_cache(maxsize=1)
def get_classifier():
    # Downloads the pretrained model on the first run and caches it locally.
    device = 0 if torch.cuda.is_available() else -1
    return pipeline(
        "sentiment-analysis",
        model=MODEL_NAME,
        tokenizer=MODEL_NAME,
        device=device
    )

class AnalyzeRequest(BaseModel):
    text: str = Field(..., min_length=2, max_length=5000)

@app.get("/")
def home():
    return FileResponse(ROOT / "static" / "index.html")

@app.get("/api/health")
def health():
    return {"status": "ok", "model": MODEL_NAME}

@app.post("/api/analyze")
def analyze(request: AnalyzeRequest):
    text = request.text.strip()
    if len(text) < 2:
        raise HTTPException(status_code=400, detail="Please enter at least 2 characters.")
    try:
        result = get_classifier()(text, truncation=True, max_length=512)[0]
        label = result["label"]
        confidence = round(float(result["score"]) * 100, 2)
        sentiment = "Positive" if label.upper() == "POSITIVE" else "Negative"
        return {
            "sentiment": sentiment,
            "label": label,
            "confidence": confidence,
            "model": MODEL_NAME,
            "text": text
        }
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Model inference failed: {str(exc)}")
