import os

try:
    from langchain_core.documents import Document
    from langchain_text_splitters import (
        RecursiveCharacterTextSplitter
    )
    from langchain_google_genai import (
        GoogleGenerativeAIEmbeddings
    )
    from langchain_chroma import Chroma

    RAG_AVAILABLE = True

except ImportError:

    RAG_AVAILABLE = False


DB_PATH = "chroma_db"


def get_vector_store():

    if not RAG_AVAILABLE:
        raise ImportError(
            "RAG packages are not installed."
        )

    embeddings = GoogleGenerativeAIEmbeddings(
        model="models/gemini-embedding-001"
    )

    return Chroma(
        collection_name="career_documents",
        embedding_function=embeddings,
        persist_directory=DB_PATH
    )


def add_document(
    text,
    source="document"
):

    if not RAG_AVAILABLE:
        return 0

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=150
    )

    chunks = splitter.split_text(text)

    documents = []

    for chunk in chunks:

        documents.append(
            Document(
                page_content=chunk,
                metadata={
                    "source": source
                }
            )
        )

    if not documents:
        return 0

    vector_store = get_vector_store()

    vector_store.add_documents(
        documents
    )

    return len(documents)


def search_documents(
    query,
    k=5
):

    if not RAG_AVAILABLE:
        return []

    vector_store = get_vector_store()

    return vector_store.similarity_search(
        query,
        k=k
    )


def build_context(
    query,
    k=5
):

    documents = search_documents(
        query,
        k
    )

    if not documents:
        return ""

    context = []

    for document in documents:

        context.append(
            document.page_content
        )

    return "\n\n".join(context)