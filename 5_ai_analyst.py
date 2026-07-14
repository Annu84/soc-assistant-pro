import os
import chromadb
from sentence_transformers import SentenceTransformer
from groq import Groq
from dotenv import load_dotenv
import streamlit as st

load_dotenv()

GROQ_MODEL = "llama-3.1-8b-instant"


# -----------------------------
# Cache heavy resources
# -----------------------------
@st.cache_resource
def get_embedder():
    return SentenceTransformer("all-MiniLM-L6-v2")


@st.cache_resource
def get_chroma():
    return chromadb.PersistentClient(path="./chroma_db")


@st.cache_resource
def get_groq():
    # Works locally (.env) and on Streamlit Cloud (Secrets)
    api_key = None
    try:
        api_key = st.secrets.get("GROQ_API_KEY")
    except Exception:
        pass  # No secrets.toml — fall back to .env

    if not api_key:
        api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise RuntimeError(
            "GROQ_API_KEY not found. Add it to Streamlit Secrets or your .env file."
        )

    return Groq(api_key=api_key)


# -----------------------------
# Main Function
# -----------------------------
def get_explanation(event_text):

    embedder = get_embedder()
    client = get_chroma()
    groq_client = get_groq()

    try:
        collection = client.get_collection("attack_knowledge")
    except Exception:
        return (
            "Knowledge base not found.\n"
            "Run 3_build_vector_db.py and ensure the chroma_db folder is deployed."
        )

    # Embed the incoming security event
    query_embedding = embedder.encode(event_text).tolist()

    # Search vector DB
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=2
    )

    matched_patterns = results["documents"][0]

    context = "\n".join(matched_patterns)

    prompt = f"""
You are a professional SOC Analyst.

Analyze the following security event.

Security Event:
{event_text}

Relevant Attack Knowledge:
{context}

Provide your answer exactly in this format.

Attack Type:
Severity:
Explanation:
Recommended Action:
"""

    try:

        response = groq_client.chat.completions.create(
            model=GROQ_MODEL,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.2,
        )

        return response.choices[0].message.content

    except Exception as e:

        return f"""
Attack Type: Unknown

Severity: Medium

Explanation:
Groq API failed.

Error:
{e}

Recommended Action:
Verify your GROQ_API_KEY and internet connection.
"""