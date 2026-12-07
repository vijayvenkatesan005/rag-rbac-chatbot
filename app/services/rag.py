from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_groq import ChatGroq

load_dotenv()

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)
vector_store = Chroma(
    persist_directory="chroma_db",
    embedding_function=embeddings
)
llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0
)

def answer(question):
    results = vector_store.similarity_search(
        question,
        k=4
    )

    context = "\n\n".join(
        f"[{r.metadata['source']}]\n{r.page_content}" for r in results
    )

    prompt = f"""Answer the question using ONLY the context below.
If the answer is not in the context, say "I don't know."
Cite the source file names in square brackets.

Context:
{context}

Question: {question}"""

    response = llm.invoke(prompt)
    return response.content

if __name__ == "__main__":
    print(answer("What was FinSolve's revenue growth in 2024?"))
    print("---")
    print(answer("What is the leave policy?"))
    print("---")
    print(answer("Who won the 2022 World Cup?"))