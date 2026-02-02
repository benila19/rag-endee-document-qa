from sentence_transformers import SentenceTransformer
from endee_client import EndeeClient

INDEX_NAME = "documents"
EMBEDDING_MODEL = "all-MiniLM-L6-v2"

def main():
    print("=" * 60)
    print("DOCUMENT INGESTION")
    print("=" * 60)

    model = SentenceTransformer(EMBEDDING_MODEL)
    client = EndeeClient()

    with open("data/sample_docs.txt", "r") as f:
        docs = [line.strip() for line in f if line.strip()]

    embeddings = model.encode(docs)
    vectors = [e.tolist() for e in embeddings]
    ids = [str(i) for i in range(len(docs))]
    metadata = [{"text": d} for d in docs]

    client.create_index(INDEX_NAME, len(vectors[0]))
    client.insert_vectors(INDEX_NAME, vectors, ids, metadata)

    print(f"✓ Indexed {len(docs)} documents")
    print("=" * 60)

if __name__ == "__main__":
    main()
