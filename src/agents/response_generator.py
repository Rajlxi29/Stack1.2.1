from src.agents.llm import llm

def generate_response(query, vector_results, graph_results):

    # Prepare vector retrieval context
    vector_context = "\n".join(
        [
            f"Content: {result['content']}\n"
            f"Metadata: {result['metadata']}"
            for result in vector_results
        ]
    )

    # Prepare graph retrieval context
    graph_context = "\n".join(
        [
            f"Node: {result}"
            for result in graph_results
        ]
    )

    prompt = f"""
You are a Codebase Analysis Assistant.

Answer questions about the given codebase using the retrieved context.

User Query:
{query}

Vector Retrieval Context:
{vector_context}

Graph Retrieval Context:
{graph_context}

Instructions:
1. Give accurate answers based on the provided context.
2. Explain relevant files, functions, classes, and dependencies.
3. Do not invent information that is not present in the context.
4. If the context is insufficient, clearly mention that.
5. Keep the answer structured and easy to understand.

Answer:
"""

    response = llm.invoke(prompt)

    return response.content
