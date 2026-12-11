
from pathlib import Path
from langchain_community.vectorstores import FAISS
from app.rag.embedding_manager import generate_embeddings


# FAISS index save karne ka location
VECTOR_STORE_PATH = (
    Path(__file__).resolve().parents[2]
    / "data"
    / "faiss_index"
)


#def create_vector_store():
def create_vector_store(pdf_path, index_path):

    # Step 1: Chunks, vectors aur embedding model lena
    chunks, vectors, embedding_model = generate_embeddings(pdf_path)

    # Step 2: Har chunk ka text extract karna
    texts = [chunk.page_content for chunk in chunks]

    # Step 3: Text aur uski corresponding embedding pair karna
    text_embeddings = list(zip(texts, vectors))

    # Step 4: Har chunk ka metadata collect karna
    metadatas = [chunk.metadata for chunk in chunks]

    # Step 5: FAISS vector store create karna
    vector_store = FAISS.from_embeddings(
        text_embeddings,
        embedding_model,
        metadatas=metadatas
    )

    # Step 6: FAISS index ko locally save karna
    #index_path → Us PDF ka FAISS index kahan save karna hai
   # vector_store.save_local(str(VECTOR_STORE_PATH))
    vector_store.save_local(str(index_path))#mtlb sbka vector alg jgh store hona chahiye, hr pdf k
    return vector_store


if __name__ == "__main__":

    # Vector store create karna
    pdf_path = "path_to_your_pdf.pdf"
    index_path = "path_to_your_index_folder"

    db = create_vector_store(pdf_path, index_path)

    print("FAISS Vector Store Created Successfully!")