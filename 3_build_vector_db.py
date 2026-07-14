import chromadb
from sentence_transformers import SentenceTransformer

kb = __import__('2_knowledge_base')
attack_patterns = kb.attack_patterns

embedder = SentenceTransformer("all-MiniLM-L6-v2")


def build_knowledge_base():
    client = chromadb.PersistentClient(path="./chroma_db")  # saves to disk, not memory

    # delete old collection if it exists, so we don't duplicate on re-run
    try:
        client.delete_collection("attack_knowledge")
    except Exception:
        pass

    collection = client.create_collection("attack_knowledge")
    for i, pattern in enumerate(attack_patterns):
        embedding = embedder.encode(pattern).tolist()
        collection.add(
            embeddings=[embedding],
            documents=[pattern],
            ids=[str(i)]
        )
        print(f"Added pattern {i+1}/{len(attack_patterns)}")
    print("Knowledge base built successfully!")


if __name__ == "__main__":
    build_knowledge_base()