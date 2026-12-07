import os
from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

load_dotenv()

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vector_store = Chroma(
    persist_directory="chroma_db",
    embedding_function=embeddings,
)

print("Chunks in database:", vector_store._collection.count())

results = vector_store.similarity_search("What is the leave policy?", k=3)

for r in results:
    print(r.metadata["department"], "|", r.metadata["source"])

from langchain_groq import ChatGroq

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0
)

response = llm.invoke("In one sentence, what is RAG in AI?")
print(response.content)



