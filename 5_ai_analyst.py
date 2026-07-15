import os
import pickle
import chromadb
from groq import Groq

# --- LLM: Groq's free tier (fast Llama inference over the network) ---
GROQ_MODEL = "llama-3.1-8b-instant"
_groq_client = None


def _get_groq_client():
    global _groq_client
    if _groq_client is None:
        api_key = os.environ.get("GROQ_API_KEY")
        if not api_key:
            return None
        _groq_client = Groq(api_key=api_key)
    return _groq_client

client = chromadb.PersistentClient(path="./chroma_db")

# Load the SAME vectorizer that was fitted in 3_build_vector_db.py,
# so queries land in the same vector space as the stored patterns.
with open("vectorizer.pkl", "rb") as f:
    vectorizer = pickle.load(f)


def get_explanation(event_text):
    try:
        collection = client.get_collection("attack_knowledge")
    except Exception:
        return "Knowledge base not found. Please run 3_build_vector_db.py first."

    query_embedding = vectorizer.transform([event_text]).toarray()[0].tolist()

    results = collection.query(query_embeddings=[query_embedding], n_results=2)
    matched_patterns = results["documents"][0]
    context = "\n".join(matched_patterns)

    prompt = f"""You are a professional SOC Analyst. Analyze this security event.
Event: {event_text}
Knowledge: {context}
Instruction: Provide a structured response exactly like this:
Attack Type: [Name]
Severity: [Low/Medium/High]
Explanation: [2 sentences]
Recommended Action: [1 sentence]
"""

    groq_client = _get_groq_client()
    if groq_client is None:
        return (
            "Attack Type: Unknown\n"
            "Severity: Medium\n"
            "Explanation: GROQ_API_KEY is not configured, so the AI analyst cannot run. "
            "Set the GROQ_API_KEY environment variable to enable live analysis.\n"
            "Recommended Action: Configure a free Groq API key at console.groq.com."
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