import json
from pydriller import Repository
from src.utils.config import RAW_DIR, REPO_DIR

def git_history():
    commit_data = []

    for commit in Repository(str(REPO_DIR)).traverse_commits():

        modified_commits = []

        for file in commit.modified_files:
            modified_commits.append({
                "filename": file.filename,
                "oldpath": file.old_path,
                "newpath": file.new_path,
                "change_type": file.change_type.name,
                "insertion": file.added_lines,
                "deletion": file.deleted_lines,
                "source_code": file.source_code
            })

        commit_info = {
            "commit_hash":commit.hash,
            "message": commit.msg,
            "author": commit.author.name,
            "email": commit.author.email,
            "committer_date": commit.committer_date.isoformat(),
            "modified_files": modified_commits
        }

        commit_data.append(commit_info)

    output_file = RAW_DIR/"commits.json"
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(commit_data, f, indent=4, ensure_ascii=False)

    print(f"The length of the extractedfile is {len(commit_data)}")
    print(f"And the data present here is {output_file}")

if __name__ == "__main__":
    git_history()
