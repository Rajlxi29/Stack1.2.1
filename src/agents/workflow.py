
from src.retrieval.hybrid_retriever import hybrid_retrieve
from src.agents.response_generator import generate_response


def run_workflow(query):

    # Step 1: Retrieve relevant vector and graph context
    retrieval_results = hybrid_retrieve(query)

    vector_results = retrieval_results["vector_results"]
    graph_results = retrieval_results["graph_results"]

    # Step 2: Generate response using ChatOpenAI
    response = generate_response(
        query=query,
        vector_results=vector_results,
        graph_results=graph_results
    )

    return response


if __name__ == "__main__":

    print("Codebase Engineering Assistant")
    print("-" * 40)

    while True:
        query = input("\nAsk a question (type 'exit' to quit): ")

        if query.lower() == "exit":
            break

        try:
            answer = run_workflow(query)
            print("\nAssistant:")
            print(answer)

        except Exception as e:
            print(f"Error: {e}")
