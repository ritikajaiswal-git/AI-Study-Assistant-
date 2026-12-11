from langchain_text_splitters import RecursiveCharacterTextSplitter
from app.rag.pdf_loader import load_pdf


#def split_documents():
def split_documents(pdf_path):#upload wala lene k liye 

    # Step 1: PDF load karna
    #documents = load_pdf()
    documents = load_pdf(pdf_path)

    # Step 2: Text splitter create karna
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    # Step 3: Documents ko chunks mein divide karna
    chunks = text_splitter.split_documents(documents)

    return chunks


if __name__ == "__main__":
    pdf_path = "path_to_your_pdf.pdf"
    chunks = split_documents(pdf_path)

    print("Total Chunks:", len(chunks))

    print("\nFirst Chunk:\n")
    print(chunks[0].page_content)

    print("\nMetadata:\n")
    print(chunks[0].metadata)