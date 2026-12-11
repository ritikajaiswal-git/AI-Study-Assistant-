#pip install langchain-huggingface sentence-transformers

from langchain_huggingface import HuggingFaceEmbeddings
from app.rag.chunking import split_documents


#def generate_embeddings():
def generate_embeddings(pdf_path):#upload wale s ho isliye

    # Step 1: PDF se generated chunks load karna
    # chunks mein Document objects ki list hogi
   # chunks = split_documents()
    chunks = split_documents(pdf_path)

    # Step 2: Embedding model initialize karna
    # all-MiniLM-L6-v2 har text ko 384-dimensional vector mein convert karta hai
    embedding_model = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    # Step 3: Har Document object se uska text extract karna
    # Sirf page_content lenge, metadata ko chunks mein preserve rakhenge
    texts = [chunk.page_content for chunk in chunks]

    # Step 4: Built-in embed_documents() method se embeddings generate karna
    # Input: Texts ki list
    # Output: Numerical vectors ki list
    vectors = embedding_model.embed_documents(texts)

    # Chunks aur unke corresponding vectors return karna
    return chunks, vectors,embedding_model


if __name__ == "__main__":

    # Embeddings generate karna
    pdf_path = "path_to_your_pdf.pdf"
    chunks, vectors = generate_embeddings(pdf_path)

    # Total chunks aur embeddings count check karna
    print("Total Chunks:", len(chunks))
    print("Total Embeddings:", len(vectors))

    # First chunk ki embedding print karna
    print("\nFirst Embedding:\n")
    print(vectors[0])

    # Vector ki dimensions check karna
    print("\nVector Dimensions:", len(vectors[0]))
