from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader


# PDF file ka path
PDF_PATH = (
    Path(__file__).resolve().parents[2]
    / "data"
    / "documents"
    / "ISLP_website.pdf"
)


def load_pdf(pdf_path):
    """Load PDF and extract text page by page."""

    loader = PyPDFLoader(str(PDF_PATH))

    documents = loader.load()

    return documents


if __name__ == "__main__":

    pages = load_pdf()

    print("Total Pages:", len(pages))

    # First page ka text print karna
    print("\nFirst Page Content:\n")
    print(pages[0].page_content[:1000])

    # First page ka metadata
    print("\nMetadata:")
    print(pages[0].metadata)
 