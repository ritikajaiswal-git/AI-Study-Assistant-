from langchain.tools import tool
from app.rag.rag_chain import generate_answer


#@tool
#def answer_from_documents(question: str) -> str:
@tool
def answer_from_documents(question: str, index_path: str) -> str:
    """Answer academic questions using the uploaded PDF documents."""

    # RAG chain se answer aur source references lena
    #generate_answer() RAG ka kaam karta hai,
    #  aur answer_from_documents() Agent ko woh kaam use karne deta hai.
   # result = generate_answer(question)
    result = generate_answer(question, index_path)

    # Sources ko readable format mein convert karna
    #once visit learning.md
    sources = "\n".join(
        f"File: {source['source']}, Page: {source['page']}"
        for source in result["sources"]
    )

    # Answer ke saath sources return karna
    return f"""
    Answer:
    {result['answer']}

    Sources:
    {sources}
    """