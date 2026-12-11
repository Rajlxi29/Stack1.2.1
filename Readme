# Codebase Engineering Knowledge Graph

An AI-powered codebase analysis assistant that combines **Graph-Based Retrieval-Augmented Generation (Graph RAG)** with semantic search to understand software repositories, their code structure, dependencies, and development history.

The project uses Python AST parsing, NetworkX, FAISS, LangChain, and OpenRouter to build a knowledge graph and answer natural-language questions about a codebase.

## 1. Project Overview

Understanding a large software repository can be challenging because its source files, functions, dependencies, contributors, and development history are spread across multiple files and directories.

This project addresses that problem by building a knowledge graph of a software repository and combining it with vector-based semantic retrieval.

Users can ask questions such as:

- Who are the major contributors to the repository?
- Which functions and classes are defined in a particular file?
- What are the dependencies between different modules?
- Which files were modified in a particular commit?
- How are different components of the codebase connected?
- What is the purpose of a particular function or module?

## 2. Key Features

- **Repository Ingestion:** Clones a GitHub repository and extracts its development history.
- **Git History Analysis:** Extracts commits, authors, modified files, and commit metadata using PyDriller.
- **GitHub Data Extraction:** Retrieves pull requests and issues using PyGithub.
- **AST-Based Code Analysis:** Extracts classes, functions, imports, and function calls from Python source files.
- **Dependency Analysis:** Identifies internal module dependencies and external package dependencies.
- **Knowledge Graph Construction:** Builds a directed graph using NetworkX to represent relationships between code entities and repository metadata.
- **Vector Search:** Uses sentence-transformer embeddings and FAISS for semantic retrieval.
- **Hybrid Retrieval:** Combines vector similarity search with graph-based retrieval to obtain relevant codebase context.
- **LLM-Based Answer Generation:** Uses ChatOpenAI through OpenRouter to generate natural-language responses from retrieved context.

## 3. System Architecture

```text
                  GitHub Repository
                         |
                         v
                 Repository Ingestion
                         |
              +----------+----------+
              |          |          |
              v          v          v
          Git History  GitHub Data  Source Code
              |          |          |
              v          v          v
          Commits      Issues     AST Parser
          Authors      PRs           |
          Files                     v
                              Dependency Analysis
                                     |
                                     v
                              Processed Metadata
                                     |
                      +--------------+--------------+
                      |                             |
                      v                             v
                Knowledge Graph                Vector Store
                  NetworkX                       FAISS
                      |                             |
                      +--------------+--------------+
                                     |
                                     v
                               Hybrid Retrieval
                                     |
                                     v
                              Retrieved Context
                                     |
                                     v
                              OpenRouter LLM
                                     |
                                     v
                                Final Answer
```

## 4. Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Repository Ingestion | Git, PyDriller |
| GitHub API | PyGithub |
| Code Analysis | Python AST |
| Dependency Analysis | Python |
| Knowledge Graph | NetworkX |
| Embeddings | Sentence Transformers |
| Vector Database | FAISS |
| LLM Integration | LangChain |
| LLM Provider | OpenRouter |
| Model Interface | ChatOpenAI |

## 5. Project Structure

```text
Codebase-Engineering-Graph/
│
├── data/
│   ├── raw/
│   │   └── repository/
│   │
│   ├── ingestion/
│   │   ├── commits.json
│   │   ├── issues.json
│   │   └── pull_requests.json
│   │
│   ├── processed/
│   │   ├── code_analysis.json
│   │   └── dependencies.json
│   │
│   └── graph/
│       ├── knowledge_graph.graphml
│       └── faiss_index/
│
├── src/
│   ├── ingestion/
│   │   ├── clone_repo.py
│   │   ├── git_history.py
│   │   ├── github_data.py
│   │   └── pipeline.py
│   │
│   ├── code_analysis/
│   │   ├── ast_parser.py
│   │   └── dependency_analyzer.py
│   │
│   ├── graph/
│   │   ├── graph_builder.py
│   │   └── graph_queries.py
│   │
│   ├── retrieval/
│   │   ├── vector_store.py
│   │   ├── retriever.py
│   │   └── hybrid_retriever.py
│   │
│   ├── agents/
│   │   ├── llm.py
│   │   ├── prompts.py
│   │   ├── response_generator.py
│   │   └── workflow.py
│   │
│   └── utils/
│       └── config.py
│
├── .env
├── .gitignore
└── main.py
```

## 6. Installation and Setup

### Prerequisites

- Python 3.10+
- Git
- OpenRouter API key
- GitHub personal access token (optional, useful for authenticated API access)

### Clone the project

```bash
git clone <your-project-repository-url>
cd Codebase-Engineering-Graph
```

### Create a virtual environment

```bash
python -m venv genv
```

Activate it on Windows:

```bash
genv\Scripts\activate
```

### Install dependencies

```bash
pip install python-dotenv
pip install pydriller PyGithub
pip install networkx
pip install sentence-transformers faiss-cpu
pip install langchain-community langchain-huggingface
pip install langchain-openai
```

### Configure environment variables

Create a `.env` file in the project root:

```env
REPO_URL=https://github.com/Rajlxi29/swasthya-mitra.git

GITHUB_TOKEN=your_github_token

OPENAI_API_KEY=your_openrouter_api_key

OPENAI_API_BASE=https://openrouter.ai/api/v1
```

Keep `.env` out of version control.

## 7. Execution Guide

Run the following commands from the project root.

### Step 1: Repository ingestion

```bash
python -m src.ingestion.pipeline
```

This clones the repository and extracts Git commits, pull requests, and issues.

### Step 2: AST-based code analysis

```bash
python -m src.code_analysis.ast_parser
```

Extracts classes, functions, imports, and function calls from Python source files.

### Step 3: Dependency analysis

```bash
python -m src.code_analysis.dependency_analyzer
```

Identifies internal module relationships and external dependencies.

### Step 4: Knowledge graph construction

```bash
python -m src.graph.graph_builder
```

Builds the NetworkX graph using repository metadata and processed code analysis.

### Step 5: Vector store creation

```bash
python -m src.retrieval.vector_store
```

Generates embeddings and stores them in the FAISS index.

### Step 6: Run the Graph RAG assistant

```bash
python -m src.agents.workflow
```

Enter natural-language questions to retrieve relevant codebase information and generate answers using the configured LLM.

*Ensure that the extraction, graph-building, and vector-indexing steps have completed successfully before running the assistant.*

## 8. How Hybrid Retrieval Works

The project combines two retrieval approaches:

**1. Semantic Retrieval (FAISS)**

- Converts repository information into vector embeddings.
- Performs similarity search against the user's query.
- Retrieves semantically relevant documents.

**2. Graph Retrieval (NetworkX)**

- Identifies relevant graph entities.
- Traverses relationships between files, functions, classes, commits, and other repository entities.
- Retrieves connected information that may not appear in the top semantic search results.

**3. Context-Aware Response Generation**

The retrieved vector and graph contexts are combined and passed to the LLM through LangChain. The model uses this context to generate a natural-language answer.

## 9. Current Implementation Scope

The current implementation includes:

- GitHub repository cloning and metadata extraction.
- Commit, contributor, issue, and pull request ingestion.
- Python AST-based code structure extraction.
- Internal and external dependency analysis.
- NetworkX knowledge graph construction.
- FAISS vector indexing and semantic retrieval.
- Hybrid graph and vector retrieval.
- OpenRouter integration through ChatOpenAI.
- Natural-language response generation through the workflow.

## 10. Future Enhancements

- Add support for Java, JavaScript, and other programming languages using Tree-sitter.
- Improve function-call resolution and cross-file relationship mapping.
- Add more advanced graph traversal and multi-hop retrieval.
- Implement repository-specific indexing for multiple repositories.
- Develop an interactive Streamlit interface.
- Add graph visualization using PyVis.
- Integrate a FastAPI backend.
- Improve retrieval evaluation and answer accuracy.

## 11. Project Objective

The ultimate goal is to develop an intelligent engineering assistant that understands not only what code exists in a repository, but also how its components are connected and how the codebase has evolved over time.

By combining semantic retrieval, graph-based reasoning, and LLM-powered answer generation, the system aims to make software repository exploration more efficient and accessible.
