from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_groq import ChatGroq
from app.services.guardrails import is_in_scope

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

ROLE_ACCESS = {
    "engineering": ["engineering", "general"],
    "marketing": ["marketing", "general"],
    "finance": ["finance", "general"],
    "hr": ["hr", "general"],
    "employee": ["general"],
    "c_level": ["engineering", "marketing", "finance", "hr", "general"],
}

def answer(question, role):
    allowed = ROLE_ACCESS.get(role, [])

    if not allowed:
        return "Access denied: unknown role."

    if not is_in_scope(question):
        return "I can only help with questions about FinSolve and its company data."
    
    results = vector_store.similarity_search(
        question,
        k=4,
        filter={"department": {"$in": allowed}}
    )

    context = "\n\n".join(
        f"[{r.metadata['source']}]\n{r.page_content}" for r in results
    )

    prompt = f"""Answer the question using ONLY the context below.
If the answer is not in the context, reply with exactly "I don't know." and nothing else.
Cite the source file names in square brackets, but only for sources you actually used.
Do not cite anything when you don't know the answer.

Context:
{context}

Question: {question}"""

    response = llm.invoke(prompt)
    return response.content

if __name__ == "__main__":
    q = "What was FinSolve's revenue growth in 2024?"
    for role in ["finance", "c_level", "marketing", "employee", "intern"]:
        print(f"=== {role} ===")
        print(answer(q, role))
    