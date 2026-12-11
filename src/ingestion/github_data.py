import json
from github import Github, Auth
from src.utils.config import GITHUB_TOKEN, RAW_DIR

REPO_OWNER = "Rajlxi29" 
REPO_NAME = "swasthya-mitra"

issues_ouput = RAW_DIR/"issues.json"
pull_output = RAW_DIR/"pull_request.json"


def github_data():

    auth = Auth.Token(GITHUB_TOKEN) if GITHUB_TOKEN else None
    github = Github(auth=auth)

    repo = github.get_repo(f"{REPO_OWNER}/{REPO_NAME}")

    pull_requests = []

    for pr in repo.get_pulls(state="all"):
        pull_requests.append({
            "number": pr.number,
            "title": pr.title,
            "description": pr.body,
            "state": pr.state,
            "author": pr.user.login if pr.user else None,
            "created_at": pr.created_at(),
            "updated_at": pr.updated_at(),
            "merged": pr.merged,
            "change_files": pr.changed_files
        })

    issues_requests = []
    for pr in repo.get_issues(state="all"):
        if pr.pull_request is not None:

            continue
        issues_requests.append({
            "number": pr.number,
            "title": pr.title,
            "state": pr.body,
            "author": pr.user.login if pr.user else None,
            "created_at": pr.created_at.isoformat(),
            "updated-at": pr.updated_at.isoformat(),
            "labels": [label.name for label in pr.labels]
        })

    with open(pull_output, "w", encoding="utf-8") as f:
        json.dump(pull_requests, f, indent=4, ensure_ascii=False)

    with open(issues_ouput, "w", encoding="utf-8") as f:
        json.dump(issues_requests, f, indent=4, ensure_ascii=False)

    print(f"{len(pull_requests)}")
    print(f"{len(issues_requests)}")
    github.close()

if __name__ == "__main__":
    github_data()

