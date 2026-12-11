# from src.utils.config import RAW_DIR, GRAPH_DIR
# import networkx as nx
# import json

# def load_json(filename):
#     filepath = RAW_DIR/filename

#     if not filepath.exists():
#         return []

#     with open(filepath, "r", encoding="utf-8") as f:
#         output = json.load(f)

#     return output

# def build_graph():

#     graph = nx.MultiDiGraph()

#     commits = load_json("commits.json")
#     issues = load_json("issues.json")
#     pull_request = load_json("pull_requests.json")

#     for commit in commits:
#         commit_id = commit["commit_hash"]
#         author_id = commit["email"]

#         graph.add_node(
#             commit_id,
#             type="Commit",
#             message=commit["message"],
#             date=commit["committer_date"]
#         )

#         graph.add_node(
#             author_id,
#             type="Author",
#             name=commit["author"],
#             email=commit["email"]
#         )

#         graph.add_edge(
#             author_id,
#             commit_id,
#             relation="Authored by"
#         )

#         for file in commit["modified_files"]:

#             file_id = file["oldpath"] or file["newpath"]
#             if not file_id:
#                 continue

#             graph.add_node(
#                 file_id,
#                 type="File",
#                 path=file_id            
#             )

#             graph.add_edge(
#                 commit_id,
#                 file_id,
#                 relation="Modifies"
#             )

#     for issue in issues:

#         issue_id = issue["number"]

#         graph.add_node(
#             issue_id,
#             type="Issue",
#             title=issue["title"],
#             description=issue["description"] or "",
#             state=issue["state"]
#         )

#     for pr in pull_request:
#         issue_id = issue["number"]
    
#         graph.add_node(
#             issue_id,
#             type="Issue",
#             title=issue["title"],
#             description=issue["description"] or "",
#             state=issue["state"]
#         )

#     output = GRAPH_DIR/"knowledge_graph.graphml"
#     nx.write_graphml(graph, output)

#     print("Knowledge_graph is successfully_added")
#     print(f"number of nodes {graph.number_of_edges()}")
#     print(f"number of edges {graph.number_of_edges()}")
#     print(f"The file is added to {output}")

# if __name__ == "__main__":
#     build_graph()
    


import json
import networkx as nx

from pathlib import Path

from src.utils.config import (
    RAW_DIR,
    INGESTION_DIR,
    PROCESSED_DIR,
    GRAPH_DIR
)


def load_json(directory, filename):
    file_path = directory / filename

    if not file_path.exists():
        print(f"Warning: {filename} not found in {directory}")
        return []

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def build_graph():

    graph = nx.MultiDiGraph()

    # =====================================
    # 1. Git Metadata
    # =====================================

    commits = load_json(RAW_DIR, "commits.json")
    issues = load_json(RAW_DIR, "issues.json")
    pull_requests = load_json(RAW_DIR, "pull_requests.json")

    for commit in commits:

        commit_id = commit["commit_hash"]
        author_id = commit.get("author_email") or commit.get("author")

        graph.add_node(
            commit_id,
            type="Commit",
            message=commit.get("message", ""),
            date=commit.get("committer_date", "")
        )

        graph.add_node(
            author_id,
            type="Author",
            name=commit.get("author", ""),
            email=commit.get("author_email", "")
        )

        graph.add_edge(
            author_id,
            commit_id,
            relation="AUTHORED"
        )

        for file in commit.get("modified_files", []):

            file_path = file.get("new_path") or file.get("old_path")

            if not file_path:
                continue

            graph.add_node(
                file_path,
                type="File",
                path=file_path
            )

            graph.add_edge(
                commit_id,
                file_path,
                relation="MODIFIES"
            )

    # Issues
    for issue in issues:

        issue_id = f"ISSUE_{issue['number']}"

        graph.add_node(
            issue_id,
            type="Issue",
            title=issue.get("title", ""),
            description=issue.get("description") or "",
            state=issue.get("state", "")
        )

    # Pull Requests
    for pr in pull_requests:

        pr_id = f"PR_{pr['number']}"

        graph.add_node(
            pr_id,
            type="PullRequest",
            title=pr.get("title", ""),
            description=pr.get("description") or "",
            state=pr.get("state", "")
        )

    # =====================================
    # 2. AST Code Analysis
    # =====================================

    code_analysis = load_json(
        PROCESSED_DIR,
        "code_analysis.json"
    )

    for item in code_analysis:

        file_path = item["file"]

        graph.add_node(
            file_path,
            type="File",
            path=file_path
        )

        # Class nodes
        for class_info in item.get("classes", []):

            class_id = f"{file_path}::CLASS::{class_info['name']}"

            graph.add_node(
                class_id,
                type="Class",
                name=class_info["name"],
                line=class_info.get("line", 0),
                file=file_path
            )

            graph.add_edge(
                file_path,
                class_id,
                relation="DEFINES"
            )

        # Function nodes
        for function in item.get("functions", []):

            function_id = (
                f"{file_path}::FUNCTION::{function['name']}::{function['line']}"
            )

            graph.add_node(
                function_id,
                type="Function",
                name=function["name"],
                line=function.get("line", 0),
                class_name=function.get("class") or "",
                arguments=json.dumps(function.get("arguments", [])),
                file=file_path
            )

            graph.add_edge(
                file_path,
                function_id,
                relation="DEFINES"
            )

            # Connect methods to their classes
            class_name = function.get("class")

            if class_name:
                class_id = f"{file_path}::CLASS::{class_name}"

                if class_id in graph:
                    graph.add_edge(
                        class_id,
                        function_id,
                        relation="HAS_METHOD"
                    )

        # Import nodes
        for import_info in item.get("imports", []):

            module_name = import_info.get("module", "")

            if module_name:
                module_id = f"MODULE::{module_name}"

                graph.add_node(
                    module_id,
                    type="Module",
                    name=module_name
                )

                graph.add_edge(
                    file_path,
                    module_id,
                    relation="IMPORTS"
                )

    # =====================================
    # 3. Function Call Relationships
    # =====================================

    for item in code_analysis:

        file_path = item["file"]

        for call in item.get("function_calls", []):

            caller_name = call.get("called_from")

            if not caller_name:
                continue

            caller_id = (
                f"{file_path}::FUNCTION::{caller_name}"
            )

            # Find function node using its name and file
            caller_nodes = [
                node for node, data in graph.nodes(data=True)
                if data.get("type") == "Function"
                and data.get("file") == file_path
                and data.get("name") == caller_name
            ]

            if not caller_nodes:
                continue

            caller_id = caller_nodes[0]

            # Store call information as a relationship
            graph.add_node(
                f"CALL::{call['name']}",
                type="Call",
                name=call["name"]
            )

            graph.add_edge(
                caller_id,
                f"CALL::{call['name']}",
                relation="CALLS",
                line=call.get("line", 0)
            )

    # =====================================
    # 4. File Dependencies
    # =====================================

    dependency_data = load_json(
        PROCESSED_DIR,
        "dependencies.json"
    )

    for dependency in dependency_data.get("dependencies", []):

        source = dependency["source_file"]
        target = dependency["target_file"]

        if source in graph and target in graph:

            graph.add_edge(
                source,
                target,
                relation="IMPORTS"
            )

    # =====================================
    # 5. Save Knowledge Graph
    # =====================================

    GRAPH_DIR.mkdir(parents=True, exist_ok=True)

    output_file = GRAPH_DIR / "knowledge_graph.graphml"

    nx.write_graphml(graph, output_file)

    print("\nKnowledge Graph Created Successfully")
    print("Total Nodes:", graph.number_of_nodes())
    print("Total Edges:", graph.number_of_edges())
    print("Saved at:", output_file)

    return graph


if __name__ == "__main__":
    build_graph()
