from typing import List, Dict
from langchain_core.tools import tool
from services.endee_service import EndeeService
from core.config import settings

# Initialize Endee Service
endee = EndeeService(db_path=settings.ENDEE_DB_PATH)

@tool
def lookup_knowledge_base(query: str) -> str:
    """
    Useful for answering questions about specific documents, reports, or technical details stored in the knowledge base.
    Always uses this tool first when asked about internal project information.
    """
    # 1. Generate embedding for query (We need to accept text, but Endee needs vector)
    # We re-load the model here or pass a reference. For simplicity, we import locally to avoid circular deps if possible
    # But ideally this should be shared.
    from sentence_transformers import SentenceTransformer
    model = SentenceTransformer('all-MiniLM-L6-v2') 
    
    query_vector = model.encode([query])[0].tolist()
    
    # 2. Search Endee
    results = endee.search(query_vector, top_k=3)
    
    if not results:
        return "No relevant information found in the knowledge base."
    
    # 3. Format results
    formatted_results = []
    for r in results:
        # Check structure based on endee_service mock
        # Simulator returns dict with keys: 'doc', 'meta'
        content = r.get('doc', '')
        source = r.get('meta', {}).get('source', 'Unknown')
        formatted_results.append(f"Source: {source}\nContent: {content}")
        
    return "\n\n---\n\n".join(formatted_results)

@tool
def calculator(expression: str) -> str:
    """
    Useful for performing mathematical calculations. 
    Accepts a mathematical expression as a string (e.g. '200 * 5').
    """
    try:
        return str(eval(expression))
    except Exception as e:
        return f"Error calculating: {str(e)}"

# Export list of tools
DOCMIND_TOOLS = [lookup_knowledge_base, calculator]
