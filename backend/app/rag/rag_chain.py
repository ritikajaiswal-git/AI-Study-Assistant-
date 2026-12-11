  #Context ka matlab hai: User ke question se related PDF chunks ka combined text,
    #  jo hum LLM ko answer generate karne ke liye provide karte hain.


from app.rag.retreiver import retrieve_documents
from app.llm.llm_setup import model
from pathlib import Path


def generate_answer(question: str, index_path):

    # Step 1: User question ke relevant chunks retrieve karna
    documents = retrieve_documents(question, index_path)

    # Step 2: Retrieved chunks ka text combine karke context banana
    context = "\n\n".join(
        doc.page_content for doc in documents
    )

    # Step 3: Question aur context ke saath prompt banana
    prompt = f"""
    You are an AI Study Assistant.

    Answer the question using only the given context.

    Context:
    {context}

    Question:
    {question}

    If the answer is not available in the context,
    say that the information is not available in the provided document.

    Explain in simple student-friendly language.
    """

    # Step 4: LLM se answer generate karna
    response = model.invoke(prompt)

    # Step 5: Retrieved documents ke source references collect karna
    sources = []

    for doc in documents:
        #- doc.metadata mein source aur page number stored hain.
#- .get("source") source filename nikalta hai.
#- "Unknown" default value hai, agar source metadata mein nahi mila.
        source = doc.metadata.get("source", "Unknown")

        # PyPDFLoader page number zero-based hota hai
        page = doc.metadata.get("page")

        if page is not None:
            page = page + 1

        sources.append({
            "source": source,
            "page": page
        })

    # Step 6: Answer aur sources return karna
    return {
        "answer": response.content,
        "sources": sources
    }


if __name__ == "__main__":

    question = "What is Machine Learning?"
    index_path = (
        Path(__file__).resolve().parents[2]
        / "data"
        / "faiss_indexes"
        / "abc123-xyz-456"
    )

    result = generate_answer(question,index_path)

    print("\nFinal Answer:\n")
    print(result["answer"])

    print("\nSources:\n")

    for source in result["sources"]:
        print(
            f"File: {source['source']}, "
            f"Page: {source['page']}"
        )
