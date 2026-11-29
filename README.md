# ResearchMate AI: Transformer-Based NLP Project

ResearchMate AI is a web-based research assistant that lets you upload PDF papers, summarize them, ask questions about them, and compare them. The language tasks are handled by a **transformer model (Google FLAN-T5 Small)**, with lightweight **non-transformer NLP techniques** (frequency-based extractive summarization and keyword-overlap retrieval) used for retrieval, keyword extraction and as a fallback.

Built as a college Natural Language Processing project.

---

## Features

| Feature | What it does |
| --- | --- |
| **Dashboard** | Shows the number of papers, characters analyzed, unique keywords and AI engine status, with a library overview chart. |
| **Paper Library** | Upload text-based PDFs, view the library, delete papers, and generate an AI summary with keywords. |
| **Research Chat** | Ask questions about one paper or the whole library. Answers come with the source passages used. |
| **Compare Papers** | Select two or more papers to get individual summaries and a combined comparison. |

---

## How It Works

```
PDF upload ──► pypdf text extraction ──► saved to data/<id>.txt
                                              │
        ┌─────────────────────────────────────┴──────────────────────────┐
        ▼                                     ▼                          ▼
   Summarize                              Chat (Q&A)                  Compare
   FLAN-T5 prompt on first                1. Retrieve top sentences   1. Summarize each paper
   2500 characters                           by keyword overlap       2. FLAN-T5 compares the
   (fallback: extractive                  2. FLAN-T5 answers from        summaries
   sentence scoring)                         the retrieved context
                                          (fallback: show passages)
```

### Transformer component
- **Model:** `google/flan-t5-small` (encoder-decoder transformer) loaded through Hugging Face `transformers`
- **Used for:** abstractive summaries, context-grounded question answering, and paper comparison
- **Decoding:** beam search (`num_beams=4`), input truncated to 512 tokens
- **Loading:** lazy, so the model downloads and loads on the first AI request

### Non-transformer component
- **Extractive summary:** sentences are scored by average word frequency and the top 5 are returned in original order
- **Retrieval:** sentences are ranked by how many question words they share
- **Keywords:** most frequent words after stop-word removal

If the transformer model cannot load, the app keeps working using these methods and reports `retrieval fallback` as the mode.

---

## Project Structure

```
Transformer_NLP_Project/
├── app/
│   ├── main.py            # FastAPI backend and NLP logic
│   └── static/
│       └── index.html     # Single-page frontend (Chart.js dashboard)
├── data/                  # Extracted paper text (one .txt per uploaded PDF)
├── requirements.txt       # Python dependencies
├── run.bat                # One-click launcher for Windows
├── 1.jpeg, 2.jpeg, 3.jpeg # Screenshots
└── README.md
```

---

## Setup and Run

### Requirements
- Python 3.10 or newer (developed with Python 3.11)
- Internet connection on first run, to download the FLAN-T5 model

### Install

```bash
pip install -r requirements.txt
```

Dependencies: `fastapi`, `uvicorn[standard]`, `python-multipart`, `pypdf`, `transformers`, `torch`, `sentencepiece`

### Run

**Windows:** double-click `run.bat`

**Any OS:**
```bash
python -m uvicorn app.main:app --reload
```

Then open **http://127.0.0.1:8000** in your browser.

---

## API Endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | `/` | Serves the web interface |
| GET | `/api/health` | Server status and whether the model is loaded |
| GET | `/api/papers` | Lists papers with their character counts |
| POST | `/api/upload` | Uploads a PDF and extracts its text |
| POST | `/api/summarize` | Returns a summary and keywords for a paper |
| POST | `/api/chat` | Answers a question using the selected papers |
| POST | `/api/compare` | Compares two or more papers |
| DELETE | `/api/papers/{id}` | Deletes a paper |

Interactive API docs are available at `http://127.0.0.1:8000/docs`.

---

## Screenshots

| Paper Library | Research Chat | Compare Papers |
| --- | --- | --- |
| ![Paper Library](1.jpeg) | ![Research Chat](2.jpeg) | ![Compare Papers](3.jpeg) |

---

## Limitations

- **Text-based PDFs only.** Scanned PDFs need OCR, which is not included.
- **Small model.** FLAN-T5 Small is fast and runs on a CPU, but its output can be repetitive or shallow, especially when comparing long documents (see the Compare screenshot).
- **Input truncation.** Summaries use only the first ~2,500 characters of a paper, and chat uses up to ~3,000 characters of retrieved context.
- **Simple retrieval.** Keyword overlap does not capture meaning the way embedding-based retrieval would.
- **In-memory library.** Papers are reloaded from `data/` at startup, and titles default to the file name or ID.

## Possible Improvements

- Use a larger model such as FLAN-T5 Base/Large or BART for better summaries
- Replace keyword retrieval with sentence embeddings
- Split long papers into chunks and summarize each one
- Add OCR support for scanned PDFs

---

## Tech Stack

Python · FastAPI · Uvicorn · Hugging Face Transformers · PyTorch · pypdf · HTML/CSS/JavaScript · Chart.js
