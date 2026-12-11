
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

from src.utils.config import GRAPH_DIR


# Same embedding model used while creating the FAISS index
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

INDEX_PATH = GRAPH_DIR / "faiss_index"


def load_vector_store():
    if not INDEX_PATH.exists():
        raise FileNotFoundError("FAISS index not found. Run vector_store.py first.")

    return FAISS.load_local(
        str(INDEX_PATH),
        embeddings,
        allow_dangerous_deserialization=True
    )


def retrieve_documents(query, k=5):
    vector_store = load_vector_store()

    results = vector_store.similarity_search_with_score(
        query,
        k=k
    )

    retrieved_documents = []

    for document, score in results:
        retrieved_documents.append({
            "content": document.page_content,
            "metadata": document.metadata,
            "score": float(score)
        })

    return retrieved_documents


if __name__ == "__main__":
    query = input("Ask a question about your codebase: ")

    results = retrieve_documents(query)

    for index, result in enumerate(results, start=1):
        print(f"\nResult {index}")
        print("Metadata:", result["metadata"])
        print("Score:", result["score"])
        print("Content:", result["content"])
