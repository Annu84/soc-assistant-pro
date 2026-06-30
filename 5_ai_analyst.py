import chromadb
import ollama

# Initialize the client once outside the function for better performance in a server
client = chromadb.PersistentClient(path="./chroma_db")

def get_explanation(event_text):
    try:
        collection = client.get_collection("attack_knowledge")
    except:
        return "Knowledge base not found. Please run vector_db.py first."

    # Convert the suspicious event into an embedding
    query_embedding = ollama.embeddings(model="nomic-embed-text", prompt=event_text)["embedding"]

    # Search for top 2 matching attack patterns
    results = collection.query(query_embeddings=[query_embedding], n_results=2)
    matched_patterns = results["documents"][0]
    context = "\n".join(matched_patterns)

    # Build the prompt for the 1b model
    prompt = f"""You are a professional SOC Analyst. Analyze this security event.

Event: {event_text}
Knowledge: {context}

Instruction: Provide a structured response exactly like this:
Attack Type: [Name]
Severity: [Low/Medium/High]
Explanation: [2 sentences]
Recommended Action: [1 sentence]
"""

    response = ollama.chat(
        model="llama3.2:1b",
        messages=[{"role": "user", "content": prompt}]
    )

    return response["message"]["content"]