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





