from src.utils.config import REPO_DIR, REPO_URL
import subprocess

def clone():
    if REPO_DIR.exists() and (REPO_DIR/".git").exists():
        print("The repo already exists")

        subprocess.run(
            ["git", "-C", str(REPO_DIR), "pull", "--ff-only"],
            check=True
        )


    if not REPO_URL:
        raise ValueError("The URL is not valid")

    print("cloing the url")

    subprocess.run(
        ["git", "clone", REPO_URL, str(REPO_DIR)],
        check=True
    )

    print("repository cloned successfully")

if __name__ == "__main__":
    clone()