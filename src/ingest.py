import os
import chromadb

from pypdf import PdfReader
from docx import Document
from tqdm import tqdm
from sentence_transformers import SentenceTransformer

from config import (
    DATA_PATH,
    DB_PATH,
    CHUNK_SIZE,
    CHUNK_OVERLAP
)

# -----------------------------
# ChromaDB
# -----------------------------
client = chromadb.PersistentClient(path=DB_PATH)

collection = client.get_or_create_collection(
    name="documents"
)

# -----------------------------
# Embedding Model
# -----------------------------
embedding_model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

# -----------------------------
# Load PDF
# -----------------------------
def load_pdf(file_path):
    pages = []

    reader = PdfReader(file_path)

    for page_num, page in enumerate(reader.pages):
        try:
            text = page.extract_text()

            if text and text.strip():
                pages.append({
                    "text": text,
                    "source": os.path.basename(file_path),
                    "page": page_num + 1
                })

        except Exception as e:
            print(f"Error reading page {page_num + 1}: {e}")

    return pages


# -----------------------------
# Load DOCX
# -----------------------------
def load_docx(file_path):

    doc = Document(file_path)

    text = "\n".join(
        para.text
        for para in doc.paragraphs
        if para.text.strip()
    )

    return [{
        "text": text,
        "source": os.path.basename(file_path),
        "page": 1
    }]


# -----------------------------
# Load Documents
# -----------------------------
def load_documents():

    documents = []

    for file in os.listdir(DATA_PATH):

        path = os.path.join(DATA_PATH, file)

        try:

            if os.path.getsize(path) == 0:
                print(f"Skipping empty file: {file}")
                continue

            if file.lower().endswith(".pdf"):
                documents.extend(load_pdf(path))

            elif file.lower().endswith(".docx"):
                documents.extend(load_docx(path))

        except Exception as e:
            print(f"Error reading {file}: {e}")

    return documents


# -----------------------------
# Chunking
# -----------------------------
def create_chunks(documents):

    chunks = []

    for doc in documents:

        text = doc["text"]

        start = 0

        while start < len(text):

            end = start + CHUNK_SIZE

            chunk_text = text[start:end]

            chunks.append({
                "text": chunk_text,
                "source": doc["source"],
                "page": doc["page"]
            })

            start += CHUNK_SIZE - CHUNK_OVERLAP

    return chunks


# -----------------------------
# Embeddings
# -----------------------------
def create_embeddings(texts):

    embeddings = embedding_model.encode(
        texts,
        batch_size=32,
        show_progress_bar=True
    )

    return embeddings.tolist()


# -----------------------------
# Main
# -----------------------------
def main():

    print("\nLoading documents...")

    documents = load_documents()

    print(f"Loaded {len(documents)} pages/sections")

    print("\nCreating chunks...")

    chunks = create_chunks(documents)

    print(f"Created {len(chunks)} chunks")

    texts = [chunk["text"] for chunk in chunks]

    metadatas = [
        {
            "source": chunk["source"],
            "page": chunk["page"]
        }
        for chunk in chunks
    ]

    ids = [
        f"chunk_{i}"
        for i in range(len(chunks))
    ]

    print("\nGenerating embeddings...")

    embeddings = create_embeddings(texts)

    print("\nSaving to ChromaDB...")

    try:
        collection.delete(ids=ids)
    except:
        pass

    collection.add(
        ids=ids,
        documents=texts,
        embeddings=embeddings,
        metadatas=metadatas
    )

    print("\n✅ Indexing Completed Successfully!")
    print(f"Indexed {len(chunks)} chunks")


if __name__ == "__main__":
    main()