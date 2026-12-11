from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
import requests
import json
import os

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_API_BASE = os.getenv("OPENA_API_BASE")

if not OPENAI_API_KEY:
    raise ValueError("OPENAI_API_KEY is missing. Check your .env file.")

llm = ChatOpenAI(
    model="openrouter/free",
    openai_api_key=OPENAI_API_KEY,
    openai_api_base=os.getenv("OPENAI_API_BASE"),
    temperature=0,
    max_retries=5,
    timeout=30
)

if __name__ == "__main__":
    print(llm.invoke("Who is the president of india"))