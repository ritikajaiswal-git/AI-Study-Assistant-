
from pathlib import Path
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings


# Step 1: Saved FAISS index ka path define karna
# parents[2] se backend folder tak jayenge, resolve absolute path m krkr deta
# Uske andar data/faiss_index folder ka path banega
VECTOR_STORE_PATH = (
    Path(__file__).resolve().parents[2]
    / "data"
    / "faiss_index"
)


# Step 2: Previously saved FAISS vector store load karna
#def load_vector_store():
def load_vector_store(index_path):

    # Wahi embedding model load karna
    # Jisse PDF chunks ki embeddings generate ki thi
    embedding_model = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    # Saved FAISS index ko load karna
    # embedding_model future mein user question ki embedding banayega
    vector_store = FAISS.load_local(
        #str(VECTOR_STORE_PATH),
        str(index_path),
        embedding_model,
        allow_dangerous_deserialization=True
    )

    # Loaded FAISS vector store return karna
    return vector_store


# Step 3: User question ke relevant documents retrieve karna
#def retrieve_documents(question: str, k: int = 3):
def retrieve_documents(question: str, index_path, k: int = 3):

    # FAISS vector store load karna
    vector_store = load_vector_store(index_path)

    # Question ke basis par most similar chunks search karna
    # k=3 ka matlab top 3 relevant chunks return karna
    #internally ky krta h similarity search -
    # 1. User question ko numerical vector mein convert karna (embed_query)
# 2. Question vector aur stored PDF vectors ki similarity calculate karna
# 3. Similarity ke basis par chunks ko rank karna
# 4. Top-k relevant chunks retrieve karke return karna
    results = vector_store.similarity_search(
        question,
        k=k
    )

    # Retrieved Document objects ki list return karna
    return results


# Step 4: Code ko directly run karke test karna
if __name__ == "__main__":

    # Ek sample user question
    #question = "What is Machine Learning?"
    question = "What is the purpose of this book?"

    # Question ke relevant chunks retrieve karna
    index_path = "backend/data/faiss_indexes/your-document-id"
    results = retrieve_documents(question,index_path)

    # Retrieved documents ko one by one display karna
    #enumerate() Python ka built-in function hai jo list ke elements ke saath unki numbering bhi deta hai.
    for i, doc in enumerate(results, start=1):

        # Result number print karna
        print(f"\nResult {i}:")

        # Retrieved chunk ka actual text print karna
        print("Content:", doc.page_content)

        # Chunk ka source aur page number print karna
        print("Metadata:", doc.metadata)
