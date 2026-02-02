from sentence_transformers import SentenceTransformer
from endee_client import EndeeClient
import openai
import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
INDEX_NAME = "documents"
EMBEDDING_MODEL = "all-MiniLM-L6-v2"
TOP_K = 3

def ensure_index(client, model):
    print("→ Ingesting documents (local mode)")

    with open("data/sample_docs.txt", "r") as f:
        docs = [line.strip() for line in f if line.strip()]

    embeddings = model.encode(docs)
    vectors = [e.tolist() for e in embeddings]
    ids = [str(i) for i in range(len(docs))]
    metadata = [{"text": d} for d in docs]

    client.create_index(INDEX_NAME, len(vectors[0]))
    client.insert_vectors(INDEX_NAME, vectors, ids, metadata)

    print("✓ Documents indexed and ready")

def main():
    print("=" * 60)
    print("RAG QUERY SYSTEM (Endee)")
    print("=" * 60)

    if not OPENAI_API_KEY:
        print("❌ OPENAI_API_KEY missing in .env")
        return

    model = SentenceTransformer(EMBEDDING_MODEL)
    client = EndeeClient()

    ensure_index(client, model)

    print("\nReady to answer questions (type 'quit')")

    while True:
        query = input("\n💬 Ask a question: ").strip()
        if query.lower() in ["quit", "exit"]:
            break

        query_embedding = model.encode(query).tolist()
        results = client.search(INDEX_NAME, query_embedding, TOP_K)

        context = "\n".join(r["metadata"]["text"] for r in results["results"])

        prompt = f"""
Answer the question using the context below.

Context:
{context}

Question:
{query}
"""

        print("\n🤖 ANSWER (RAG Result):")
        print(context)


if __name__ == "__main__":
    main()
