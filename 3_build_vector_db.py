import chromadb
import ollama
kb = __import__('2_knowledge_base')
attack_patterns = kb.attack_patterns

def build_knowledge_base():
    client = chromadb.PersistentClient(path="./chroma_db")  # saves to disk, not memory
    
    # delete old collection if it exists, so we don't duplicate on re-run
    try:
        client.delete_collection("attack_knowledge")
    except:
        pass
    
    collection = client.create_collection("attack_knowledge")

    for i, pattern in enumerate(attack_patterns):
        embedding = ollama.embeddings(model="nomic-embed-text", prompt=pattern)["embedding"]
        collection.add(
            embeddings=[embedding],
            documents=[pattern],
            ids=[str(i)]
        )
        print(f"Added pattern {i+1}/{len(attack_patterns)}")

    print("Knowledge base built successfully!")

if __name__ == "__main__":
    build_knowledge_base()