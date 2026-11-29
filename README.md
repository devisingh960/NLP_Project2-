# TransfoMind — Transformer NLP Sentiment Analyzer

TransfoMind is a web-based Natural Language Processing (NLP) project that analyzes a piece of English text and predicts whether its sentiment is **Positive** or **Negative**.

The application uses a pretrained **DistilBERT** Transformer model fine-tuned on the **SST-2** sentiment dataset. A simple web interface sends text to a Python backend, which runs the model and returns the prediction and confidence score.

## Features

- Analyze text and predict Positive or Negative sentiment.
- Display the model's confidence score.
- Responsive frontend built with HTML, CSS, and JavaScript.
- Python backend powered by FastAPI.
- Uses Hugging Face Transformers and a pretrained DistilBERT model.
- Uses a CUDA-enabled GPU when available; otherwise, runs on the CPU.

## Technologies Used

| Part | Technology |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python, FastAPI, Uvicorn |
| NLP model | DistilBERT fine-tuned on SST-2 |
| Model library | Hugging Face Transformers |
| Deep learning | PyTorch |

## Project Structure

```text
Transformer_NLP_Project/
├── app.py                 # FastAPI backend and sentiment prediction
├── requirements.txt       # Python dependencies
├── run.bat                # Windows setup and launch script
├── README.md              # Project documentation
└── static/
    ├── index.html         # Web page structure
    ├── script.js          # Frontend interaction and API calls
    └── style.css          # Page styling
```

## Requirements

- Windows 10/11 (for the included `run.bat` instructions).
- Python 3.10 or 3.11, 64-bit.
- Internet connection for installing packages and downloading the model the first time.
- A GPU is optional. The application can run on a CPU, though predictions may be slower.

## How to Run on Windows

1. Download or extract the project ZIP file.
2. Install Python 3.10 or 3.11 (64-bit). During installation, select **Add Python to PATH**.
3. Open the extracted `Transformer_NLP_Project` folder.
4. Double-click `run.bat`.
5. Wait for the virtual environment and required Python packages to be installed.
6. On the first model startup, wait while the pretrained model is downloaded.
7. Open this address in your browser:

   **http://127.0.0.1:8000**

Keep the terminal window open while using the application. To stop the server, focus the terminal and press `Ctrl+C`.

### Run manually (optional)

Open a terminal in the project folder and run:

```bash
python -m venv .venv
```

Activate the environment on Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Start the application:

```bash
python -m uvicorn app:app --host 127.0.0.1 --port 8000
```

Then visit **http://127.0.0.1:8000**.

## How It Works

1. The user enters or pastes text into the web interface.
2. JavaScript sends the text to the backend using a `POST` request.
3. FastAPI passes the text to the Hugging Face sentiment-analysis pipeline.
4. The pretrained DistilBERT model predicts a sentiment label.
5. The backend returns the sentiment and confidence score as JSON.
6. The frontend displays the prediction and confidence score.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Opens the web application |
| GET | `/api/health` | Returns API status and model name |
| POST | `/api/analyze` | Analyzes text and returns a sentiment prediction |
| GET | `/docs` | Opens interactive FastAPI API documentation |

### Example request

Send a `POST` request to `/api/analyze` with JSON:

```json
{
  "text": "I really enjoyed this experience!"
}
```

### Example response

```json
{
  "sentiment": "Positive",
  "label": "POSITIVE",
  "confidence": 99.8,
  "model": "distilbert/distilbert-base-uncased-finetuned-sst-2-english",
  "text": "I really enjoyed this experience!"
}
```

The confidence value shown above is an example; actual predictions depend on the input text and model output.

## Model Information

- **Model:** `distilbert/distilbert-base-uncased-finetuned-sst-2-english`
- **Architecture:** DistilBERT, a compact Transformer encoder.
- **Task:** Binary sentiment classification.
- **Dataset used for fine-tuning:** SST-2.
- **Labels:** Positive and Negative.

The model is intended for English text. It does not provide a dedicated Neutral class. Neutral-style, sarcastic, mixed-sentiment, or non-English text may therefore receive a Positive or Negative prediction that does not fully represent its meaning.

## Troubleshooting

- **Python was not found:** Install Python 3.10 or 3.11 and enable **Add Python to PATH**.
- **Package installation fails:** Check your internet connection, then run `run.bat` again.
- **The first startup is slow:** The model weights are downloaded from Hugging Face the first time and may take a while.
- **Predictions are slow:** CPU inference can be slower than GPU inference. A GPU is optional.
- **The page does not open:** Confirm that the terminal reports the server is running, and visit `http://127.0.0.1:8000`.
- **Port 8000 is already in use:** Stop the other process using that port before starting this application.

## License and Acknowledgements

This project uses the pretrained DistilBERT sentiment model distributed through Hugging Face Transformers. Refer to the model page and the relevant library licenses for model and dependency terms.

---

**Project Name:** TransfoMind — Transformer NLP Sentiment Analyzer
