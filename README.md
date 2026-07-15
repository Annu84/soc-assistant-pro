# SOC Assistant

An AI-assisted Security Operations Center (SOC) dashboard that analyzes raw security logs, automatically detects attack patterns, and uses a RAG pipeline with an LLM to explain each incident and recommend a response.

## ✨ Key Features
- **Smart Detection Engine** — rule-based and behavioral detection for SQL Injection, Brute Force, DDoS, and Time-of-Day anomalies.
- **RAG-Augmented AI** — Retrieval-Augmented Generation (RAG) with ChromaDB gives the AI domain-specific security knowledge before it explains an incident.
- **Live AI Analysis** — uses Groq's API (Llama 3.1 8B) to generate structured, human-readable incident explanations and recommended actions.
- **Single-File Dashboard** — a lightweight Streamlit app, no separate frontend/backend servers to run.

## 🔗 Live Demo
https://soc-assistant-pro-1.onrender.com/

## 🛠️ Technology Stack
- **AI:** Groq API (`llama-3.1-8b-instant`) for analysis, `sentence-transformers` (`all-MiniLM-L6-v2`) for local embeddings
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

## 🔗 Live Demo
[Add your Streamlit Community Cloud link here once deployed]

## 📝 Notes
Built for educational purposes as a SOC simulation. All detection logic is rule-based/behavioral; the AI layer explains findings rather than replacing the detection engine.
