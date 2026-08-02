import os

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma



CHROMA_DIR = "chroma_store"


embeddings = HuggingFaceEmbeddings(
    model_name="all-MiniLM-L6-v2"
)


vectorstore = Chroma(
    persist_directory="chroma_store",
    embedding_function=embeddings,
)


def index_pdf(pdf_path: str) -> str:
    """
    Load a PDF, split it into chunks,
    create embeddings, and store them in ChromaDB.
    Multiple PDFs are supported.
    """

    # Clear previous documents from the vector store collection
    try:
        data = vectorstore.get()
        if data and "ids" in data and data["ids"]:
            vectorstore.delete(ids=data["ids"])
            print(f"Cleared {len(data['ids'])} existing chunks from vector store.")
    except Exception as e:
        print(f"Error clearing previous vector store: {e}")

    loader = PyPDFLoader(pdf_path)
    documents = loader.load()

    
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100,
    )

    chunks = splitter.split_documents(documents)

    
    filename = os.path.basename(pdf_path)

    for chunk in chunks:
        chunk.metadata["source"] = filename

    
    vectorstore.add_documents(chunks)

    return (
        f"'{filename}' indexed successfully. "
        f"Added {len(chunks)} chunks to the knowledge base."
    )