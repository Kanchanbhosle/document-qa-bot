import chromadb
import google.generativeai as genai

from sentence_transformers import SentenceTransformer

from config import (
    GEMINI_API_KEY,
    DB_PATH,
    TOP_K
)

# Gemini
genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")

# Embedding Model
embedding_model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

# ChromaDB
client = chromadb.PersistentClient(path=DB_PATH)

collection = client.get_collection(
    name="documents"
)


def retrieve(query):

    query_embedding = embedding_model.encode(
        query
    ).tolist()

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=TOP_K
    )

    return results


def generate_answer(query):

    results = retrieve(query)

    docs = results["documents"][0]
    metadata = results["metadatas"][0]

    context = "\n\n".join(docs)

    prompt = f"""
You are a document question-answering assistant.

Use ONLY the information provided in the context.

If the answer is not present in the context, respond:

'I could not find the answer in the provided documents.'

Context:
{context}

Question:
{query}
"""

    response = model.generate_content(prompt)

    citations = []

    for item in metadata:
        citations.append(
            f"{item['source']} (Page {item['page']})"
        )

    return {
        "answer": response.text,
        "sources": citations,
        "chunks": docs
    }