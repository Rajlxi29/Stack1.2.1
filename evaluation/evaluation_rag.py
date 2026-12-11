
from datasets import Dataset
from ragas import evaluate
from ragas.metrics import (
    faithfulness,
    answer_relevancy,
    context_precision,
    context_recall
)

from src.retrieval.retriever import retrieve_documents
from src.retrieval.hybrid_retriever import hybrid_retrieve
from src.agents.response_generator import generate_response
from src.agents.llm import llm

test_cases = [
    {
        "question": "Who are the contributors to this repository?",
        "ground_truth": "The repository contributors are identified through Git commit author metadata."
    },
    {
        "question": "Which classes and functions are defined in the project?",
        "ground_truth": "Classes and functions are extracted from Python source files using AST parsing."
    },
    {
        "question": "How are dependencies between modules identified?",
        "ground_truth": "Module dependencies are identified by analyzing import statements and mapping internal modules."
    }
]


def run_evaluation(retrieval_type):

    questions = []
    answers = []
    contexts = []
    ground_truths = []

    for case in test_cases:

        query = case["question"]

        if retrieval_type == "RAG":

            vector_results = retrieve_documents(query)

            graph_results = []

        else:

            results = hybrid_retrieve(query)

            vector_results = results["vector_results"]
            graph_results = results["graph_results"]

        # Generate answer
        answer = generate_response(
            query,
            vector_results,
            graph_results
        )

        # Combine retrieved context
        retrieved_context = [
            result["content"] for result in vector_results
        ]

        retrieved_context.extend(
            [str(result) for result in graph_results]
        )

        questions.append(query)
        answers.append(answer)
        contexts.append(retrieved_context)
        ground_truths.append(case["ground_truth"])

    dataset = Dataset.from_dict({
        "question": questions,
        "answer": answers,
        "contexts": contexts,
        "ground_truth": ground_truths
    })

    scores = evaluate(
        dataset,
        metrics=[
            faithfulness,
            answer_relevancy,
            context_precision,
            context_recall
        ],
        llm=llm
    )

    return scores


if __name__ == "__main__":

    print("\nEvaluating Traditional RAG...")
    rag_scores = run_evaluation("RAG")

    print("\nEvaluating Graph RAG...")
    graph_rag_scores = run_evaluation("GRAPH_RAG")

    print("\nTraditional RAG Results:")
    print(rag_scores)

    print("\nGraph RAG Results:")
    print(graph_rag_scores)
