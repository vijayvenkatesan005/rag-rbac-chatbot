from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

classifier = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0
)

SCOPE_PROMPT = """You are a classifier for FinSolve Technologies' internal assistant.
The assistant only answers questions about the company: its finances, marketing,
HR policies, engineering, and employee handbook.

Reply with exactly one word:
IN_SCOPE if the question is about FinSolve or working there
OUT_OF_SCOPE if it is unrelated (general knowledge, coding help, jokes, poems, etc.)

Question: {question}"""

def is_in_scope(question):
    response = classifier.invoke(SCOPE_PROMPT.format(question=question))
    label = response.content.strip().upper()
    return label == "IN_SCOPE"

if __name__ == "__main__":
    tests = [
        "What was FinSolve's revenue growth in 2024?",
        "What is the leave policy?",
        "Who won the 2022 World Cup?",
        "Write me a poem about cats",
        "How do I reverse a list in Python?",
    ]

    for q in tests:
        print(is_in_scope(q), "|", q)