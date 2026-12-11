from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.documents import Document
import json

from src.utils.config import RAW_DIR, GRAPH_DIR

model = HuggingFaceEmbeddings(
    model="sentence-transformers/all-MiniLM-L6-v2"
)
print("move_forward")

def load_file(filename):
    with open(RAW_DIR / filename, encoding="utf-8") as f:
        added_file = json.load(f)
    print(f"added_file {added_file}")
    return added_file

def file_creation():
    documents = []

    commits = load_file("commits.json")

    for commit in commits:
        content = f"""
        Commit Message: {commit.get('message', '')}
        Author: {commit.get('author', '')}
        Date: {commit.get('committer_date', '')}
        """
        documents.append(
            Document(
                page_content=content,
                metadata={
                    "type": "commit",
                    "commit_hash": commit.get("commit_hash", "")
                }
            )
        )

        for file in commit.get("modified_files"):

            file_content = f"""
            File: {file.get('filename', '')}
            Change Type: {file.get('change_type', '')}
            Insertions: {file.get('insertions', 0)}
            Deletions: {file.get('deletions', 0)}
            Source Code:
            {file.get('source_code') or ''}
            """
            documents.append(
                Document(
                    page_content=file_content,
                    meta_data={
                        "type": "file",
                        "commit_hash": commit.get("commit_hash", ""),
                        "filename": file.get("filename")
                    }
                )
            )

    issues = load_file("issues.json")

    for issue in issues:
        issue_content=f"""
                Issue: {issue.get('title', '')}
                Description: {issue.get('description', '')}
                State: {issue.get('state', '')}
                """,
        documents.append(
            Document(
                page_content=issue_content,
                meta_data={
                    "type": "issue",
                    "number": issue.get("number", "")
                }
            )
        )

    pull_request = load_file("pull_request.json")

    for pr in pull_request:
        pr_content =f"""
                Pull Request: {pr.get('title', '')}
                Description: {pr.get('description', '')}
                State: {pr.get('state', '')}
                """
        documents.append(
            Document(
                page_content=pr_content,
                meta_data={
                    "type": "pr",
                    "number": pr.get("number", "")
                }
            )
        )

    return documents


def build_graph():
    document = file_creation()

    vectorstore = FAISS.from_documents(document, model)
    GRAPH_DIR.mkdir(parents=True, exist_ok=True)
    vectorstore.save_local(str(GRAPH_DIR / "faiss_index"))

    print(len(document))

    print("The graph is created ")

if __name__ == "__main__":
    build_graph()