from pathlib import Path

data_folder = Path("resources/data")
documents = []

for file in data_folder.rglob("*.md"):
    text = file.read_text(encoding="utf-8")
    documents.append({
        "text": text,
        "department": file.parent.name,
        "source": file.name,
    })

print("Loaded", len(documents), "documents")
print(documents[0]["department"], "|", documents[0]["text"][:200])

from langchain_text_splitters import RecursiveCharacterTextSplitter

splitter = RecursiveCharacterTextSplitter(
    chunk_size=800,
    chunk_overlap=100
)

chunks = []

for doc in documents:
    pieces = splitter.split_text(doc["text"])
    for piece in pieces:
        chunks.append({
            "text": piece,
            "department": doc["department"],
            "source": doc["source"],
        })

print("Created", len(chunks), "chunks")
print(chunks[5])

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

texts = [c["text"] for c in chunks]
metadatas = [{"department": c["department"], "source": c["source"]} for c in chunks]

import shutil
shutil.rmtree("chroma_db", ignore_errors=True)

vector_store = Chroma.from_texts(
    texts=texts,
    embedding=embeddings,
    metadatas=metadatas,
    persist_directory="chroma_db"
)

print("Stored", vector_store._collection.count(), "chunks in Chroma")

results = vector_store.similarity_search(
    "What was the company's revenue?",
    k=3
)

for r in results:
    print(r.metadata["department"], "|", r.metadata["source"], "|", r.page_content[:80])





