from pathlib import Path
from dotenv import load_dotenv
import os

ROOT_DIR = Path(__file__).resolve().parents[2]

load_dotenv(ROOT_DIR/".env")

REPO_URL = os.getenv("GIT_REPOSITORY")
GITHUB_TOKEN = os.getenv("GIT_TOKEN")

DATA_DIR = ROOT_DIR/"data"

RAW_DIR = DATA_DIR/ "raw"
REPO_DIR = RAW_DIR/ "repositories"

INGESTION_DIR = DATA_DIR/"ingestion"
PROCESSED_DIR = DATA_DIR/"processed"
GRAPH_DIR = DATA_DIR/"graph"

for directories in [
    RAW_DIR,
    INGESTION_DIR,
    PROCESSED_DIR,
    GRAPH_DIR
 ]:
  directories.mkdir(parents=True, exist_ok=True)