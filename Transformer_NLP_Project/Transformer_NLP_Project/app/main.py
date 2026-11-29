import os, uuid, re
from pathlib import Path
from collections import Counter
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from pypdf import PdfReader

BASE = Path(__file__).resolve().parent.parent
DATA = BASE / "data"
DATA.mkdir(exist_ok=True)
PAPERS = {}

app = FastAPI(title="ResearchMate AI Advanced")

# Load saved paper text when the server starts
for f in DATA.glob("*.txt"):
    PAPERS[f.stem] = {"id": f.stem, "title": f.stem, "text": f.read_text(encoding="utf-8", errors="ignore")}

_model = None
_tokenizer = None
_model_error = None

def load_model():
    global _model, _tokenizer, _model_error
    if _model is not None:
        return True
    if _model_error:
        return False
    try:
        from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
        name = "google/flan-t5-small"
        _tokenizer = AutoTokenizer.from_pretrained(name)
        _model = AutoModelForSeq2SeqLM.from_pretrained(name)
        return True
    except Exception as e:
        _model_error = str(e)
        return False

def generate(prompt, max_tokens=180):
    if not load_model():
        return None
    try:
        inputs = _tokenizer(prompt, return_tensors="pt", truncation=True, max_length=512)
        output = _model.generate(**inputs, max_new_tokens=max_tokens, num_beams=4)
        return _tokenizer.decode(output[0], skip_special_tokens=True).strip()
    except Exception:
        return None

def sentences(text):
    return [s.strip() for s in re.split(r'(?<=[.!?])\s+', text) if len(s.strip()) > 35]

def extractive_summary(text, limit=5):
    parts = sentences(text)
    if not parts:
        return text[:700]
    words = re.findall(r'\b[a-zA-Z]{3,}\b', text.lower())
    freq = Counter(words)
    scored = []
    for i, s in enumerate(parts):
        sw = re.findall(r'\b[a-zA-Z]{3,}\b', s.lower())
        score = sum(freq[w] for w in sw) / max(len(sw), 1)
        scored.append((score, i, s))
    selected = sorted(sorted(scored, reverse=True)[:limit], key=lambda x:x[1])
    return " ".join(x[2] for x in selected)

def summarize(text):
    prompt = "Summarize this research paper in 5 concise bullet points. Do not copy the full text. Focus on objective, method, findings and conclusion:\n" + text[:2500]
    result = generate(prompt, 160)
    return result if result else extractive_summary(text)

def keywords(text, count=12):
    words = re.findall(r'\b[a-zA-Z]{4,}\b', text.lower())
    stop = set("this that with from have were been their about which using used into also than then they them these those research paper results study method methods based proposed show shows".split())
    return [w for w,n in Counter(w for w in words if w not in stop).most_common(count)]

def retrieve(text, question, count=4):
    qwords = set(re.findall(r'\b[a-zA-Z]{3,}\b', question.lower()))
    chunks = sentences(text)
    ranked = sorted(chunks, key=lambda s: len(qwords & set(re.findall(r'\b[a-zA-Z]{3,}\b', s.lower()))), reverse=True)
    return ranked[:count]

@app.get("/")
def home():
    return FileResponse(BASE / "app" / "static" / "index.html")

@app.get("/api/health")
def health():
    return {"status":"ok", "model_loaded":_model is not None, "model_error":_model_error}

@app.get("/api/papers")
def papers():
    return [{"id":p["id"],"title":p["title"],"characters":len(p["text"])} for p in PAPERS.values()]

@app.post("/api/upload")
async def upload(file: UploadFile = File(...)):
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(400, "Please upload a PDF file.")
    try:
        import io
        reader = PdfReader(io.BytesIO(await file.read()))
        text = "\n".join(page.extract_text() or "" for page in reader.pages)
    except Exception as e:
        raise HTTPException(400, "Could not read PDF: " + str(e))
    if len(text.strip()) < 100:
        raise HTTPException(400, "No readable text found. Scanned PDFs need OCR.")
    pid = uuid.uuid4().hex[:10]
    title = Path(file.filename).stem
    PAPERS[pid] = {"id":pid,"title":title,"text":text}
    (DATA / f"{pid}.txt").write_text(text, encoding="utf-8")
    return {"id":pid,"title":title,"message":"Paper uploaded successfully"}

class PaperRequest(BaseModel):
    paper_id: str

class ChatRequest(BaseModel):
    question: str
    paper_ids: list[str] = []

class CompareRequest(BaseModel):
    paper_ids: list[str]

@app.post("/api/summarize")
def summary(req: PaperRequest):
    p = PAPERS.get(req.paper_id)
    if not p: raise HTTPException(404, "Paper not found")
    result = summarize(p["text"])
    return {"title":p["title"],"summary":result,"keywords":keywords(p["text"])}

@app.post("/api/chat")
def chat(req: ChatRequest):
    if not req.question.strip(): raise HTTPException(400, "Enter a question")
    selected = [PAPERS[x] for x in req.paper_ids if x in PAPERS] if req.paper_ids else list(PAPERS.values())
    if not selected: raise HTTPException(400, "Upload a paper first")
    evidence = []
    for p in selected:
        for s in retrieve(p["text"], req.question, 3):
            evidence.append(f"[{p['title']}] {s}")
    context = "\n".join(evidence)[:3000]
    prompt = "Answer the question using only the context. If the context does not contain the answer, say that the paper does not provide enough information. Give a clear concise answer.\nContext:\n" + context + "\nQuestion: " + req.question
    answer = generate(prompt, 180)
    if not answer:
        answer = "AI generation model is not available. Relevant passages:\n" + "\n".join(evidence[:3])
    return {"answer":answer,"sources":evidence[:4],"mode":"FLAN-T5" if _model else "retrieval fallback"}

@app.post("/api/compare")
def compare(req: CompareRequest):
    selected = [PAPERS[x] for x in req.paper_ids if x in PAPERS]
    if len(selected) < 2: raise HTTPException(400, "Select at least two papers")
    output = []
    for p in selected:
        output.append({"title":p["title"],"summary":summarize(p["text"]),"keywords":keywords(p["text"],8)})
    prompt = "Compare these research paper summaries. Explain similarities, differences, methods and possible research gaps. Do not invent facts:\n" + "\n".join(x["title"]+": "+x["summary"] for x in output)
    result = generate(prompt, 220)
    return {"papers":output,"comparison":result or "Individual summaries are shown above. AI comparison model is unavailable."}

@app.delete("/api/papers/{pid}")
def delete_paper(pid: str):
    if pid not in PAPERS: raise HTTPException(404, "Paper not found")
    del PAPERS[pid]
    (DATA / f"{pid}.txt").unlink(missing_ok=True)
    return {"message":"Deleted"}
