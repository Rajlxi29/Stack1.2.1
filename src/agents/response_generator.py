from agents.llm import llm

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
    You are a Codebase Analysis Assistant specializing in repository-grounded
    question answering.

    Your task is to answer the user's question using ONLY the retrieved
    repository context.

    USER QUERY:
    {query}

    VECTOR RETRIEVAL CONTEXT:
    {vector_context}

    GRAPH RETRIEVAL CONTEXT:
    {graph_context}

    STRICT RULES:

    1. Treat the retrieved contexts as the only source of factual information.
    2. Never use general programming knowledge to guess what the repository
    implements.
    3. Do not assume that a technology, framework, database, feature, or
    dependency is implemented just because it is commonly used with another
    technology.
    4. Every factual claim must be supported by the retrieved context.
    5. Do not invent file names, class names, function names, versions,
    configurations, or implementation details.
    6. Distinguish between:
    - Implemented: directly supported by code or configuration.
    - Mentioned: referenced in documentation but not verified in code.
    - Unverified: insufficient evidence in the retrieved context.
    7. If the context does not establish an answer, explicitly say:
    "The retrieved repository context does not provide sufficient evidence
    to answer this question."
    8. Do not combine unrelated technologies into an assumed architecture.
    9. When possible, mention the exact source file supporting each claim.
    10. Keep the answer concise and directly relevant to the user's question.

    IMPORTANT:
    If only one framework is found in the retrieved context, do not introduce
    additional frameworks.
    If no framework is found, do not guess.

    ANSWER:
    """
    
    response = llm.invoke(prompt)

    return response.content
