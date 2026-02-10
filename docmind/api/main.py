from fastapi import FastAPI, BackgroundTasks
from api.schemas import QueryRequest, QueryResponse, IngestionResponse
from agents.master_agent import agent_instance
from ingestion.worker import run_ingestion
import uvicorn
from core.config import settings

app = FastAPI(
    title="DocMind API",
    description="Agentic RAG System using Endee Vector Database",
    version="1.0.0"
)

@app.get("/")
def health_check():
    return {"status": "ok", "service": "DocMind Agent"}

@app.post("/chat", response_model=QueryResponse)
async def chat_endpoint(request: QueryRequest):
    """
    Primary endpoint to interact with the DocMind Agent.
    """
    print(f"📨 Received query: {request.query}")
    
    # Run the agent
    result = agent_instance.run(request.query)
    
    # Extract output (this depends on LangChain's return format)
    # ReAct agent returns {'input': ..., 'output': ...}
    answer = result.get("output", "I couldn't generate an answer.")
    
    # TODO: Extract intermediate steps for citations if possible
    # For now, we return empty sources or parse them from logs if we enhanced the tool
    
    return QueryResponse(
        answer=answer,
        sources=[] # We can enhance Agent to return structured sources later
    )

@app.post("/ingest", response_model=IngestionResponse)
async def trigger_ingestion(background_tasks: BackgroundTasks):
    """
    Triggers the document ingestion pipeline in the background.
    """
    background_tasks.add_task(run_ingestion)
    return IngestionResponse(
        status="accepted",
        message="Ingestion started in background. Check logs for progress."
    )

if __name__ == "__main__":
    uvicorn.run(
        "api.main:app", 
        host=settings.API_HOST, 
        port=settings.API_PORT, 
        reload=True
    )
