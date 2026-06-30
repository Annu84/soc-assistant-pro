# SOC Assistant Pro 🛡️🤖

![Dashboard Preview](docs/dashboard.png)

> **Watch the Live AI Analysis:**  
> ![Project Demo](docs/demo.webp)

A professional-grade, AI-powered Security Operations Center (SOC) dashboard. This tool analyzes raw security logs, automatically detects sophisticated attack patterns, and uses a local LLM to provide detailed explanations and response directives.

## ✨ Key Features
- **Smart Detection Engine**: Rule-based and behavioral detection for SQL Injection, DDoS, and Time-of-Day anomalies.
- **RAG-Augmented AI**: Uses Retrieval-Augmented Generation (RAG) with ChromaDB to provide domain-specific knowledge to the AI.
- **Premium Dashboard**: A modern, real-time UI built with Next.js and Tailwind CSS.
- **Local & Private**: All analysis runs locally using **Ollama** (llama3.2:1b). No data leaves your machine.
- **Full-Stack Architecture**: Decoupled FastAPI backend and Next.js frontend.

## 🛠️ Technology Stack
- **AI**: Ollama (llama3.2:1b, nomic-embed-text)
- **Backend**: FastAPI (Python)
- **Database**: ChromaDB (Vector Store)
- **Frontend**: Next.js 15, Tailwind CSS, Lucide Icons

## 🚀 Getting Started

### 1. Prerequisites
- [Ollama](https://ollama.com/) installed and running.
- Python 3.10+
- Node.js & npm

### 2. Setup AI Models
Run these commands in your terminal:
```bash
ollama pull llama3.2:1b
ollama pull nomic-embed-text
```

### 3. Installation & Run
One command to rule them all:
```bash
python 7_launch_dashboard.py
```
Open **http://localhost:3000** to view your dashboard.

## 📁 Project Structure
1. `1_log_generator.py`: Simulated attack data generator.
2. `2_knowledge_base.py`: Security definitions and mitigation strategies.
3. `3_build_vector_db.py`: Vectorizes the KB into ChromaDB.
4. `4_anomaly_detector.py`: Scans logs for suspicious activity.
5. `5_ai_analyst.py`: Generates the AI explanations.
6. `6_backend_api.py`: The FastAPI server endpoints.
7. `7_launch_dashboard.py`: Master orchestration script.

---
*Built for educational purposes as a professional-grade SOC simulation.*
