# RAG-Based Document Question Answering using Endee

## Project Overview
This project implements a Retrieval-Augmented Generation (RAG) system that allows
users to ask natural language questions over a set of documents. The system uses
semantic search to retrieve relevant document chunks and generates answers based
on the retrieved context.

The project demonstrates how vector databases enable intelligent information
retrieval in modern AI applications.

---

## Problem Statement
Traditional keyword-based search systems fail to capture semantic meaning.
This project addresses that limitation by using vector embeddings and similarity
search to retrieve relevant information and support question answering.

---

## System Design / Technical Approach

1. Documents are loaded and converted into vector embeddings using
   Sentence Transformers.
2. Embeddings are stored in an Endee-compatible vector database.
3. User queries are embedded and searched using cosine similarity.
4. Top relevant documents are retrieved and used as context for answer generation.
5. The system follows a Retrieval-Augmented Generation (RAG) workflow.

---

## Use Case Demonstrated
- Semantic Search
- Retrieval-Augmented Generation (RAG)
- AI-powered document question answering

---

## How Endee Is Used
Endee is used as the vector database abstraction responsible for:
- Creating vector indexes
- Storing document embeddings
- Performing semantic similarity search

For local development environments where Docker is unavailable, an
Endee-compatible in-memory vector store is used that mirrors the Endee API
behavior. This preserves the same indexing and search workflow while ensuring
easy execution.

---

## Project Structure
├── app.py # RAG query application
├── ingest.py # Document ingestion script
├── endee_client.py # Endee-compatible vector database
├── data/
│ └── sample_docs.txt # Sample documents
├── requirements.txt
└── README.md


---

## Setup Instructions

### 1. Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

pip install -r requirements.txt

python app.py

Notes on LLM Integration :

The architecture is designed to easily integrate external LLMs such as OpenAI
or HuggingFace models. For ease of evaluation and local execution, the current
implementation returns answers based on retrieved context, demonstrating a
complete RAG pipeline without external API dependencies.

Future Enhancements:

Docker-based Endee server deployment
PDF document ingestion
Web UI using Streamlit
Integration with external LLM APIs