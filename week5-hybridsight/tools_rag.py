from langchain_core.tools import tool

from ingest import vectorstore


@tool
def search_documents(query: str) -> str:
    """
    Search the uploaded PDF documents stored in the vector database.
    ALWAYS use this tool whenever the user asks anything that could be answered
    from uploaded PDFs, lecture notes, assignments, reports, books,
    research papers, manuals, resumes, or any uploaded document.
    If a PDF has been uploaded, prefer this tool over your own knowledge.
    Do NOT answer from memory if the answer may exist in the uploaded documents.
    """

    # Check if any PDFs have been uploaded
    if vectorstore._collection.count() == 0:
        return "No PDF has been uploaded yet. Please upload a document first."

    # Create retriever
    retriever = vectorstore.as_retriever(
        search_kwargs={"k": 5}
    )

    # Retrieve relevant chunks
    docs = retriever.invoke(query)

    if not docs:
        return "No relevant information was found in the uploaded documents."

    results = []

    for doc in docs:
        page = doc.metadata.get("page", "?")
        source = doc.metadata.get("source", "Unknown PDF")

        results.append(
            f"Source: {source}\n"
            f"Page: {page}\n\n"
            f"{doc.page_content}"
        )

    return "\n\n" + ("-" * 50) + "\n\n".join(results)