from ingestion.clone_repo import clone
from ingestion.git_history import git_history
from ingestion.github_data import github_data

def pipelining():

    print("Cloning the github repository")
    clone()

    print("Extracting pull_requests and issues")
    git_history()

    print("saving the merges and commits")
    github_data()

if __name__ == "__main__":
    pipelining()