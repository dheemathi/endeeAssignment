import requests
import json
from services.endee_service import EndeeService
from core.config import settings
try:
    from sentence_transformers import SentenceTransformer
except ImportError:
    SentenceTransformer = None

class MasterAgent:
    def __init__(self):
        print(f"🤖 Initializing DocMind Agent (Custom RAG Implementation)...")
        
        # Initialize Endee
        self.endee = EndeeService(db_path=settings.ENDEE_DB_PATH)
        
        # Initialize Embedding Model
        # We load it here to be ready.
        if SentenceTransformer:
            self.model = SentenceTransformer('all-MiniLM-L6-v2')
            print("🧠 Embedding model loaded.")
        else:
            self.model = None
            print("⚠️ SentenceTransformer not found. Semantic search disabled.")

    def run(self, query: str):
        """
        Executes the RAG workflow:
        1. Retrieve context from Endee
        2. Construct prompt
        3. Call Ollama
        """
        context_text = ""
        
        # 1. Retrieve
        if self.model and self.endee:
            try:
                print(f"🔍 Searching knowledge base for: {query}")
                query_vector = self.model.encode([query])[0].tolist()
                results = self.endee.search(query_vector, top_k=3)
                
                # Deduplicate and format
                # Assuming results is list of dicts with 'doc' and 'meta'
                # (See services/endee_service.py for structure)
                docs = []
                for r in results:
                    content = r.get('doc', '')
                    source = r.get('meta', {}).get('source', 'Unknown')
                    docs.append(f"Source: {source}\nContent: {content}")
                
                if docs:
                    context_text = "\n\n".join(docs)
                    print(f"✅ Found {len(docs)} documents.")
                else:
                    print("⚠️ No relevant documents found.")
                    
            except Exception as e:
                print(f"⚠️ Retrieval failed: {e}")
        
        # 2. Construct Prompt
        system_prompt = (
            "You are DocMind, an expert research assistant. "
            "Use the provided context to answer the question. "
            "If the answer is not in the context, say so, but try to be helpful. "
            "Always cite sources if provided."
        )
        
        user_prompt = f"Context:\n{context_text}\n\nQuestion: {query}"
        
        # 3. Call Ollama
        try:
            payload = {
                "model": settings.LLM_MODEL,
                "prompt": f"{system_prompt}\n\n{user_prompt}",
                "stream": False
            }
            
            response = requests.post(f"{settings.OLLAMA_BASE_URL}/api/generate", json=payload)
            response.raise_for_status()
            
            result_json = response.json()
            answer = result_json.get("response", "")
            
            return {
                "output": answer,
                "citations": [] # We can parse citations from answer if needed
            }
            
        except Exception as e:
            return {"output": f"Error calling LLM: {str(e)}\nMake sure Ollama is running!"}

# Singleton instance
agent_instance = MasterAgent()
