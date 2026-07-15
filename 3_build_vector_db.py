import pickle
import chromadb
from sklearn.feature_extraction.text import TfidfVectorizer

kb = __import__('2_knowledge_base')
attack_patterns = kb.attack_patterns


def build_knowledge_base():
    # TF-IDF instead of a transformer model: no PyTorch, tiny memory footprint,
    # fine for a small, fixed knowledge base like this one.
    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform(attack_patterns).toarray()

    # Save the fitted vectorizer so 5_ai_analyst.py can transform new
    # queries into the SAME vector space at request time.
    with open("vectorizer.pkl", "wb") as f:
        pickle.dump(vectorizer, f)

    client = chromadb.PersistentClient(path="./chroma_db")

    try:
        client.delete_collection("attack_knowledge")
    except Exception:
        pass

    collection = client.create_collection("attack_knowledge")
    for i, (pattern, vector) in enumerate(zip(attack_patterns, vectors)):
        collection.add(
            embeddings=[vector.tolist()],
            documents=[pattern],
            ids=[str(i)]
        )
        print(f"Added pattern {i+1}/{len(attack_patterns)}")
    print("Knowledge base built successfully!")


if __name__ == "__main__":
    build_knowledge_base()