# SOC Assistant

An AI-assisted Security Operations Center (SOC) dashboard that analyzes raw security logs, automatically detects attack patterns, and uses a RAG pipeline with an LLM to explain each incident and recommend a response.

## ✨ Key Features
- **Smart Detection Engine** — rule-based and behavioral detection for SQL Injection, Brute Force, DDoS, and Time-of-Day anomalies.
- **RAG-Augmented AI** — Retrieval-Augmented Generation (RAG) with ChromaDB gives the AI domain-specific security knowledge before it explains an incident.
- **Live AI Analysis** — uses Groq's API (Llama 3.1 8B) to generate structured, human-readable incident explanations and recommended actions.
- **Single-File Dashboard** — a lightweight Streamlit app, no separate frontend/backend servers to run.

## 🔗 Live Demo
https://soc-assistant-pro-1.onrender.com/

*Note: First load may take 30-60s if the demo has been idle (free-tier hosting spins down after inactivity).*

## 🛠️ Technology Stack
- **AI:** Groq API (`llama-3.1-8b-instant`) for analysis, scikit-learn TF-IDF for lightweight embeddings
- **Vector Store:** ChromaDB
- **Dashboard:** Streamlit
- **Language:** Python

## 🚀 Getting Started

### 1. Prerequisites
- Python 3.10+
- A free Groq API key from [console.groq.com](https://console.groq.com) (no credit card required)

### 2. Installation
```bash
pip install -r requirements.txt
```

### 3. Configure your API key
Create a `.env` file in the project root:
```
GROQ_API_KEY=your_key_here
```

### 4. Build the knowledge base
```bash
python 3_build_vector_db.py
```

### 5. Launch the dashboard
```bash
streamlit run soc_streamlit_app.py
```
Open the local URL Streamlit prints (usually `http://localhost:8501`).

## 📁 Project Structure
```
soc_assistant/
├── 1_log_generator.py      # Simulated attack data generator
├── 2_knowledge_base.py      # Security definitions and mitigation strategies
├── 3_build_vector_db.py     # Vectorizes the KB into ChromaDB
├── 4_anomaly_detector.py    # Scans logs for suspicious activity
├── 5_ai_analyst.py          # RAG + Groq-powered AI explanations
├── soc_streamlit_app.py     # Dashboard entry point
├── data/                    # Sample logs
└── chroma_db/               # Vector store (generated)
```

## 🔄 Architecture Decisions

This project was originally built with Ollama (local LLM) and a Next.js + FastAPI split architecture. It was later redesigned for free-tier cloud hosting:

- **Ollama → Groq API**: Local LLM inference isn't feasible on free hosting (insufficient RAM/compute). Swapped to Groq's hosted API for fast, free-tier-friendly inference while keeping the same RAG pipeline.
- **sentence-transformers → TF-IDF**: PyTorch-based embeddings alone need 500MB+ RAM, exceeding free hosting limits. Switched to scikit-learn's TF-IDF vectorizer — lighter weight, appropriate for this project's small, fixed knowledge base.
- **Next.js + FastAPI → Streamlit**: Simplified from a two-server architecture to a single Streamlit app, removing CORS/deployment complexity for a project of this scope.

These changes reduced peak memory usage from 500MB+ to ~230MB, enabling deployment on Render's free tier.

## 📝 Notes
Built for educational purposes as a SOC simulation. All detection logic is rule-based/behavioral; the AI layer explains findings rather than replacing the detection engine.
