from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi import HTTPException
from fastapi.responses import JSONResponse
from pydantic import HttpUrl, BaseModel
from agents.workflow import run_workflow

class RespositoryAnalsyer(BaseModel):
    repo_url: HttpUrl

class RespositoryQuery(BaseModel):
    query: str
    repository_id: str

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_headers=["*"],
    allow_methods=["*"],
    allow_credentials=True
)

@app.get("/")
async def Home():
    return {
        "status": "success",
        "message": "Welcome to the CodebaseAI"
    }

@app.get("/health")
async def health():
    return {
        "status": "success",
        "message": "The app is runnig fine"
    }

@app.get("/respositries")
async def resposiries():
    try:
        repositories = [
            {
                "name": "Swasthya-Mitra",
                "language": "Java and python",
                "type": "Springboot based health"
            },
            {
                "name": "Stock monitoring",
                "language": "Python",
                "type": "AgenticAI based StockPrice monitoring system"
            }
        ]
        return JSONResponse(
            content = {
                "status":"success",
                "repositories": repositories
            }
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/repositories/analyse")
async def analyse(repo: RespositoryAnalsyer):
    try:

        repo_link = str(repo.repo_url)

        # result = ingestion_pipeline(repo_link)

        return {
            "status": "success",
            "message": "The repository is ingested properly"
        }

    except Exception as e:
        raise HTTPException(status_code=400, detail="")

@app.post("/repositories/query")
async def query(repo: RespositoryQuery):
    print("Hit the API")
    print("The query is", repo.query)
    print("The Id is", repo.repository_id)
    try:
        query = repo.query
        result = run_workflow(query)

        return {
            "status": "success",
            "message": "The query is ben proccessed",
            "repository_id": repo.repository_id,
            "result": result
        }
    
    except Exception as e:
        print("QueryError", repr(e))
        raise HTTPException(status=500, content=str(e))

