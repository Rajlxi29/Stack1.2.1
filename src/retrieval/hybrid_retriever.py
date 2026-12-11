
from src.retrieval.retriever import retrieve_documents
from src.graph.graph_queries import (
    load_graph,
    node_details,
    related_nodes
)


def hybrid_retrieve(query, k=5):
    # Step 1: Retrieve semantically similar documents
    vector_results = retrieve_documents(query, k)

    # Step 2: Load knowledge graph
    graph = load_graph()

    graph_results = []

    # Step 3: Extract graph relationships using vector results
    visited_nodes = set()

    for result in vector_results:
        metadata = result["metadata"]

        # Identify relevant graph nodes
        possible_ids = []

        if metadata.get("commit_hash"):
            possible_ids.append(metadata["commit_hash"])

        if metadata.get("filename"):
            possible_ids.append(metadata["filename"])

        if metadata.get("number") is not None:
            node_type = metadata.get("type")

            if node_type == "issue":
                possible_ids.append(f"ISSUE_{metadata['number']}")

            elif node_type == "pull_request":
                possible_ids.append(f"PR_{metadata['number']}")

        # Find related nodes
        for node_id in possible_ids:
            if node_id in visited_nodes:
                continue

            visited_nodes.add(node_id)

            details = node_details(graph, node_id)

            if details:
                graph_results.append(details)

            related = related_nodes(graph, node_id)

            for item in related:
                related_id = item["node_id"]

                if related_id not in visited_nodes:
                    visited_nodes.add(related_id)

                    related_details = node_details(
                        graph, related_id
                    )

                    if related_details:
                        graph_results.append(related_details)

    return {
        "query": query,
        "vector_results": vector_results,
        "graph_results": graph_results
    }


if __name__ == "__main__":
    query = input("Ask a question about your codebase: ")

    results = hybrid_retrieve(query)

    print("\n========== VECTOR RESULTS ==========")

    for item in results["vector_results"]:
        print("\nContent:", item["content"])
        print("Metadata:", item["metadata"])

    print("\n========== GRAPH RESULTS ==========")

    for item in results["graph_results"]:
        print("\nNode:", item)
