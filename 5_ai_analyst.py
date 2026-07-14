import os
import chromadb
from sentence_transformers import SentenceTransformer
from groq import Groq
from dotenv import load_dotenv
load_dotenv()
import streamlit as st
print("Step 1")
import os

print("Step 2")
import chromadb

print("Step 3")
from sentence_transformers import SentenceTransformer

print("Step 4")
from groq import Groq

print("Step 5")
import streamlit as st

print("Step 6")

@st.cache_resource
def get_embedder():
    return SentenceTransformer("all-MiniLM-L6-v2")

@st.cache_resource
def get_chroma():
    return chromadb.PersistentClient(path="./chroma_db")

@st.cache_resource
def get_groq():
    return Groq(api_key=st.secrets["GROQ_API_KEY"])
GROQ_MODEL = "llama-3.1-8b-instant"

def get_explanation(event_text):
    embedder = get_embedder()
    client = get_chroma()
    groq_client = get_groq()

    try:
        collection = client.get_collection("attack_knowledge")
    except Exception:
        return "Knowledge base not found. Please run 3_build_vector_db.py first."

    query_embedding = embedder.encode(event_text).tolist()

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=2
    )

    matched_patterns = results["documents"][0]
    context = "\n".join(matched_patterns)

    # Build the prompt for the LLM
    prompt = f"""You are a professional SOC Analyst. Analyze this security event.
Event: {event_text}
Knowledge: {context}
Instruction: Provide a structured response exactly like this:
Attack Type: [Name]
Severity: [Low/Medium/High]
Explanation: [2 sentences]
Recommended Action: [1 sentence]
"""

    try:
        st.secrets["GROQ_API_KEY"]
    except KeyError:
        return (
            "Attack Type: Unknown\n"
            "Severity: Medium\n"
            "Explanation: GROQ_API_KEY is missing from Streamlit Secrets.\n"
            "Recommended Action: Add GROQ_API_KEY in Streamlit App Settings → Secrets."
        )

    try:
        response = groq_client.chat.completions.create(
            model=GROQ_MODEL,
            messages=[{"role": "user", "content": prompt}],
        )
        return response.choices[0].message.content
    except Exception as e:
        return (
            f"Attack Type: Unknown\n"
            f"Severity: Medium\n"
            f"Explanation: The AI analyst call failed ({e}).\n"
            f"Recommended Action: Check GROQ_API_KEY and network connectivity."
        )