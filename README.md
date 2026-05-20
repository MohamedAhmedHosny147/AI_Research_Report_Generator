[README.md](https://github.com/user-attachments/files/28069533/README.md)
# 📄 AI Research Report Generator

A full-stack AI-powered application that generates detailed, structured research reports on any topic using **Groq (LLaMA 3)** as the LLM engine, **FastAPI** as the backend, and **Streamlit** as the frontend.

---

## 🏗️ Architecture

```
User → Streamlit UI → FastAPI Backend → Groq LLM API
                    ↓
             JSON Response
                    ↓
         Streamlit displays report + download
```

---

## 📁 Project Structure

```
project/
│
├── backend/
│   ├── main.py            ← FastAPI server (POST /generate endpoint)
│   ├── ai_engine.py       ← Groq API integration & prompt builder
│   ├── requirements.txt   ← Backend dependencies
│   └── .env               ← API key config (NOT committed to Git)
│
├── frontend/
│   ├── app.py             ← Streamlit UI
│   └── requirements.txt   ← Frontend dependencies
│
├── requirements.txt       ← Combined dependencies
├── .gitignore
└── README.md
```

---

## ⚙️ Setup & Installation

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/ai-research-report-generator.git
cd ai-research-report-generator
```

### 2. Create a Virtual Environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Get a Free Groq API Key

1. Go to [https://console.groq.com](https://console.groq.com)
2. Sign up for a free account
3. Navigate to **API Keys** → **Create API Key**
4. Copy the key

### 5. Configure Environment Variables

Open `backend/.env` and add your API key:

```env
GROQ_API_KEY=your_actual_api_key_here
GROQ_MODEL=llama3-8b-8192
```

---

## 🚀 Running the Application

You need **two terminals** running simultaneously:

### Terminal 1 — Start the FastAPI Backend

```bash
cd backend
python main.py
```

Backend will run at: `http://localhost:8000`

You can verify it's working by visiting:
- `http://localhost:8000/` → health check
- `http://localhost:8000/docs` → interactive Swagger API docs

### Terminal 2 — Start the Streamlit Frontend

```bash
cd frontend
streamlit run app.py
```

Frontend will open at: `http://localhost:8501`

---

## 📡 API Reference

### `POST /generate`

Generate a detailed research report for a given topic.

**Request Body:**
```json
{
  "topic": "Transformer models in Natural Language Processing"
}
```

**Success Response (200):**
```json
{
  "success": true,
  "topic": "Transformer models in Natural Language Processing",
  "report": "# Research Report: Transformer models...\n\n## 1. Executive Summary\n...",
  "model": "llama3-8b-8192",
  "tokens_used": 1842,
  "message": "Report generated successfully."
}
```

**Error Response (500):**
```json
{
  "detail": "GROQ_API_KEY is not set in the .env file."
}
```

---

## 🎯 Features

| Feature | Description |
|---|---|
| 🔍 Topic Input | Enter any research topic (3–300 chars) |
| ⚡ Generate Report | One-click report generation |
| ⏳ Loading Spinner | Visual feedback during generation |
| 📑 Structured Report | 9 standardized sections |
| 📥 Download Button | Save report as `.txt` file |
| 📊 Meta Info | Shows model name, tokens used, timestamp |
| 🌐 API Docs | FastAPI auto-generated Swagger UI |

---

## 📋 Report Structure

Each generated report includes:

1. **Executive Summary**
2. **Introduction**
3. **Core Concepts & Definitions**
4. **Current State & Key Developments**
5. **Applications & Use Cases**
6. **Challenges & Limitations**
7. **Future Directions**
8. **Conclusion**
9. **References & Further Reading**

---

## 🔧 Available Groq Models

Update `GROQ_MODEL` in `backend/.env`:

| Model | Speed | Context | Notes |
|---|---|---|---|
| `llama3-8b-8192` | ⚡ Fast | 8K | Recommended (free) |
| `llama3-70b-8192` | 🐢 Slower | 8K | Higher quality |
| `mixtral-8x7b-32768` | ⚡ Fast | 32K | Long context |

---

## 🔒 Security Notes

- **Never commit your `.env` file** — it's listed in `.gitignore`
- For production deployment, use environment variables directly (not `.env`)
- The `.env` file in the repo is a **template only** — replace the placeholder with your real key

---

## 🛠️ Tech Stack

- **Backend:** FastAPI, Uvicorn, Pydantic
- **Frontend:** Streamlit, Requests
- **LLM:** Groq API (LLaMA 3)
- **Config:** python-dotenv

---

## 👤 Author

Built as part of an AI/NLP university assignment.
