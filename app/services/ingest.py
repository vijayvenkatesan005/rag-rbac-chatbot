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




