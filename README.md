# 🧠 TransfoMind – Transformer NLP Sentiment Analyzer

**TransfoMind** is a full-stack Natural Language Processing (NLP) application that analyzes text and predicts its sentiment as **Positive** or **Negative** using a pretrained Transformer-based DistilBERT model.

The application provides a modern, interactive web interface where users can enter text, analyze its sentiment, and view the prediction along with the model's confidence score.

## 🚀 Features

- **AI-Powered Sentiment Analysis:** Uses a pretrained DistilBERT Transformer model.
- **Positive and Negative Classification:** Identifies the overall sentiment of input text.
- **Confidence Score:** Displays the model's prediction confidence as a percentage.
- **Interactive Web Interface:** Clean, modern, and responsive dashboard.
- **Real-Time Analysis:** Processes user input through a FastAPI backend.
- **Example Inputs:** Includes sample positive and negative text for testing.
- **GPU Support:** Automatically uses CUDA when available, otherwise runs on CPU.
- **REST API:** Provides endpoints for health checking and sentiment analysis.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend development |
| FastAPI | REST API framework |
| Hugging Face Transformers | Transformer model integration |
| DistilBERT | Sentiment classification |
| PyTorch | Deep learning framework |
| HTML5 | Frontend structure |
| CSS3 | Frontend styling |
| JavaScript | Frontend functionality |
| Uvicorn | ASGI server |

## 🤖 Machine Learning Model

This project uses the pretrained **DistilBERT model fine-tuned on the SST-2 (Stanford Sentiment Treebank) dataset**.

**Model:** `distilbert/distilbert-base-uncased-finetuned-sst-2-english`

The model performs binary sentiment classification:

- **POSITIVE:** The input text expresses a positive sentiment.
- **NEGATIVE:** The input text expresses a negative sentiment.

The model returns a confidence score indicating how strongly it supports its predicted class.

## 📂 Project Structure

```text
Transformer_NLP_Project/
│
├── app.py                  # FastAPI backend
├── requirements.txt        # Python dependencies
├── run.bat                 # Windows startup script
├── README.md               # Project documentation
│
├── static/
│   ├── index.html          # Web application interface
│   ├── style.css           # UI styling
│   └── script.js           # Frontend logic
│
├── 1.jpeg                  # Project image
├── 2.jpeg                  # Project image
├── 3.jpeg                  # Project image
└── WhatsApp Image ...jpeg  # Project image
```

## 💻 Installation and Setup

### Prerequisites

Make sure you have installed:

- Python 3.10 or 3.11 (64-bit recommended)
- pip (Python package manager)
- Internet connection for initial setup and model download
- A modern web browser

### Step 1: Download the Project

Clone the repository:

```bash
git clone <your-repository-url>
```

Navigate to the project directory:

```bash
cd Transformer_NLP_Project
```

Alternatively, download and extract the project ZIP file.

### Step 2: Run the Application on Windows

Simply double-click:

```text
run.bat
```

The startup script automatically:

1. Checks whether Python is installed.
2. Creates a virtual environment.
3. Installs the required dependencies.
4. Starts the FastAPI server.

### Step 3: Open the Application

Once the server starts, open your browser and visit:

```text
http://127.0.0.1:8000
```

You can now enter text and analyze its sentiment.

**Note:** Keep the terminal window open while using the application. Press `Ctrl + C` to stop the server.

## ⚙️ Manual Installation

You can also start the project manually.

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the FastAPI server:

```bash
uvicorn app:app --host 127.0.0.1 --port 8000
```

## 🔗 API Endpoints

The application provides the following REST API endpoints:

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Loads the web application |
| GET | `/api/health` | Checks API health and model information |
| POST | `/api/analyze` | Performs sentiment analysis |
| GET | `/docs` | Opens interactive API documentation |

### Example API Request

**Endpoint:**

```text
POST /api/analyze
```

**Request Body:**

```json
{
  "text": "I really enjoyed this experience!"
}
```

**Example Response:**

```json
{
  "sentiment": "Positive",
  "label": "POSITIVE",
  "confidence": 99.8,
  "model": "distilbert/distilbert-base-uncased-finetuned-sst-2-english",
  "text": "I really enjoyed this experience!"
}
```

### Interactive API Documentation

FastAPI automatically generates API documentation.

Visit:

```text
http://127.0.0.1:8000/docs
```

## 📊 How It Works

1. The user enters text into the web interface.
2. JavaScript sends the input to the FastAPI backend.
3. FastAPI receives and validates the text.
4. The pretrained DistilBERT model processes the input.
5. The model predicts the sentiment and confidence score.
6. The backend returns the prediction as JSON.
7. The frontend displays the sentiment and confidence score.

## ⚠️ Limitations

- The model supports binary sentiment classification (Positive and Negative).
- It does not provide a dedicated Neutral classification.
- The model is primarily designed for English text.
- Sarcasm, complex emotions, and mixed sentiments may affect prediction accuracy.
- Input text is limited to 5,000 characters by the application.
- The model may truncate text beyond its 512-token processing limit.
- The first execution may take longer because the pretrained model needs to be downloaded and loaded.

## 🔮 Future Enhancements

- Add Neutral sentiment classification.
- Support multiple languages.
- Implement sentiment visualization and analytics.
- Add sentiment history and downloadable reports.
- Integrate additional Transformer models.
- Improve model performance on complex and mixed sentiments.

## 👨‍💻 Project Information

**Project Name:** TransfoMind – Transformer NLP Sentiment Analyzer

**Domain:** Artificial Intelligence and Natural Language Processing

**Core Concept:** Transformer-Based Sentiment Analysis

**Model:** DistilBERT (Fine-tuned on SST-2)

**Backend:** Python and FastAPI

**Frontend:** HTML, CSS, and JavaScript

---

⭐ If you find this project useful, consider giving the repository a star!

**TransfoMind – Understand the feeling behind every word.**
