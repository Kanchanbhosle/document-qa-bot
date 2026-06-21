# 📚 Document Q&A Bot Using Retrieval-Augmented Generation (RAG)

## Project Overview

This project is a Retrieval-Augmented Generation (RAG) based Document Question Answering Bot built using Python. The application enables users to ask natural language questions about a collection of documents and receive accurate, grounded answers generated from the retrieved document content.

The system implements a complete RAG pipeline including document ingestion, chunking, embedding generation, vector storage, similarity search, retrieval, and answer generation using Google's Gemini model.

---

# Features

* Load and process multiple PDF documents
* Extract text and metadata from documents
* Chunk documents with overlap for context preservation
* Generate semantic embeddings using Sentence Transformers
* Store embeddings in ChromaDB
* Persistent vector database storage
* Retrieve relevant chunks using similarity search
* Generate grounded answers using Gemini
* Display source citations with page numbers
* Handle unanswerable questions gracefully
* Interactive command-line interface

---

# Tech Stack

## Programming Language

* Python 3.11+

## Libraries Used

| Library               | Purpose                         |
| --------------------- | ------------------------------- |
| chromadb              | Vector database                 |
| sentence-transformers | Text embeddings                 |
| google-generativeai   | Gemini integration              |
| pypdf                 | PDF text extraction             |
| python-docx           | DOCX support                    |
| tqdm                  | Progress tracking               |
| python-dotenv         | Environment variable management |

---

# Embedding Model

**Model Used**

```text
all-MiniLM-L6-v2
```

### Why this model?

* Lightweight and efficient
* Strong semantic search performance
* Free and local execution
* Suitable for small and medium-sized RAG systems

---

# Vector Database

**Database Used**

```text
ChromaDB
```

### Why ChromaDB?

* Persistent storage
* Easy setup
* Fast vector similarity search
* Well suited for local RAG applications

---

# Architecture Overview

## RAG Pipeline

```text
Documents
    │
    ▼
Document Ingestion
    │
    ▼
Text Extraction
    │
    ▼
Chunking
    │
    ▼
Embedding Generation
    │
    ▼
ChromaDB Storage
    │
    ▼
User Query
    │
    ▼
Query Embedding
    │
    ▼
Similarity Search
    │
    ▼
Retrieved Chunks
    │
    ▼
Gemini LLM
    │
    ▼
Grounded Answer + Citations
```

---

# Project Structure

```text
document-qa-bot/
│
├── .env
├── .gitignore
├── README.md
├── requirements.txt
│
├── data/
│   ├── 9-cloud-computing.pdf
│   ├── cybersecurity_sb_factsheets_all.pdf
│   ├── SMB_University_120307_Networking_Fundamentals.pdf
│   ├── DSIL_Lib_E1312881659.pdf
│
├── db/
│
└── src/
    ├── __init__.py
    ├── config.py
    ├── ingest.py
    ├── query.py
    └── main.py
```

---

# Document Collection

The knowledge base consists of multiple documents related to:

* Cloud Computing
* Networking Fundamentals
* Cybersecurity
* Information Technology

### Documents Used

* 9-cloud-computing.pdf
* cybersecurity_sb_factsheets_all.pdf
* SMB_University_120307_Networking_Fundamentals.pdf
* DSIL_Lib_E1312881659.pdf

These documents are stored inside the `data/` directory and are indexed into ChromaDB.

---

# Chunking Strategy

## Strategy Used

Fixed-size chunking with overlap.

### Configuration

```python
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200
```

### Why this strategy?

Fixed-size chunking:

* Produces consistent chunk lengths
* Simplifies processing
* Improves retrieval efficiency

Chunk overlap helps preserve context across chunk boundaries and reduces information loss.

---

# Environment Variables

Create a `.env` file in the project root.

```env
GEMINI_API_KEY=YOUR_GEMINI_API_KEY
```

Get your API key from:

https://aistudio.google.com

Never commit API keys to GitHub.

---

# Installation

## Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/document-qa-bot.git

cd document-qa-bot
```

---

## Create Virtual Environment

### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

### Linux / Mac

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Running the Indexing Pipeline

The indexing pipeline loads documents, creates chunks, generates embeddings, and stores them in ChromaDB.

Run:

```bash
python src/ingest.py
```

Expected Output:

```text
Loading documents...
Creating chunks...
Generating embeddings...
Saving to ChromaDB...

✅ Indexing Completed Successfully!
Indexed 180 chunks
```

---

# Running the Question Answering Bot

Run:

```bash
python src/main.py
```

Example:

```text
============================================================
📚 Document Q&A Bot
============================================================

Ask a question (or type exit):
```

---

# Example Queries

### Query 1

```text
What is networking?
```

### Query 2

```text
What are the advantages of cloud computing?
```

### Query 3

```text
Explain Software as a Service.
```

### Query 4

```text
What is the OSI model?
```

### Query 5

```text
What are cybersecurity threats?
```

---

# Example Unanswerable Question

```text
Who won the FIFA World Cup 2018?
```

Expected Response:

```text
I could not find the answer in the provided documents.
```

This demonstrates that the system only answers using retrieved context and avoids hallucinations.

---

# Source Citations

Every generated answer includes source references.

Example:

```text
Sources:
- SMB_University_120307_Networking_Fundamentals.pdf (Page 3)
- SMB_University_120307_Networking_Fundamentals.pdf (Page 10)
```

The system also displays the retrieved chunks used for answer generation.

---

# Known Limitations

* Supports PDF documents only in the current dataset
* Fixed-size chunking may split sentences
* Retrieval quality depends on document quality
* No reranking model implemented
* Limited to information available in uploaded documents

---

# Future Improvements

* Streamlit web interface
* Hybrid search (keyword + semantic search)
* Document upload functionality
* Conversation memory
* Support for TXT, DOCX, and HTML files
* Reranking for improved retrieval accuracy

---

# Assignment Requirements Coverage

| Requirement                  | Status |
| ---------------------------- | ------ |
| Document Ingestion           | ✅      |
| PDF Support                  | ✅      |
| Text Chunking                | ✅      |
| Metadata Storage             | ✅      |
| Embeddings                   | ✅      |
| Batched Embeddings           | ✅      |
| Vector Database              | ✅      |
| Persistent Storage           | ✅      |
| Similarity Retrieval         | ✅      |
| Configurable Top-K Retrieval | ✅      |
| LLM-Based Answer Generation  | ✅      |
| Source Citations             | ✅      |
| Interactive CLI Interface    | ✅      |
| Hallucination Prevention     | ✅      |

---

# Author

**Kanchan Bhosle**

B.Tech Computer Science & Engineering (Cyber Security)

Aspiring AI Engineer | MERN Stack Developer | Cybersecurity Enthusiast

---

# License

This project was developed as part of an AI Engineering Internship Assignment focused on implementing a complete Retrieval-Augmented Generation (RAG) pipeline from scratch.
