from pydantic import BaseModel
from typing import List, Optional, Any

class QueryRequest(BaseModel):
    query: str
    
class QueryResponse(BaseModel):
    answer: str
    sources: List[str] = []
    
class IngestionResponse(BaseModel):
    status: str
    message: str
