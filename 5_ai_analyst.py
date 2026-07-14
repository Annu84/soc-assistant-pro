import os
import chromadb
from sentence_transformers import SentenceTransformer
from groq import Groq
from dotenv import load_dotenv
load_dotenv()
# --- Embeddings: local, free, no API needed ---
# Small model (~80MB), runs fine on CPU / free-tier hosting RAM.
embedder = SentenceTransformer("all-MiniLM-L6-v2")

# --- LLM: Groq's free tier (fast Llama inference over the network) ---
# Get a free API key at https://console.groq.com (no credit card required)
# and set it as an environment variable: GROQ_API_KEY
groq_client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
GROQ_MODEL = "llama-3.1-8b-instant"

client = chromadb.PersistentClient(path="./chroma_db")


def get_explanation(event_text):
    try:
        collection = client.get_collection("attack_knowledge")
    except Exception:
        return "Knowledge base not found. Please run 3_build_vector_db.py first."

    # Convert the suspicious event into an embedding (local model, no network call)
    query_embedding = embedder.encode(event_text).tolist()

    # Search for top 2 matching attack patterns
    results = collection.query(query_embeddings=[query_embedding], n_results=2)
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

    if not os.environ.get("GROQ_API_KEY"):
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