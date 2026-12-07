from pathlib import Path

data_folder = Path("resources/data")

for file in data_folder.rglob("*.md"):
    print(file.name, "->", file.parent.name)

