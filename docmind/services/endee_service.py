import os
import json
from typing import List, Dict, Any

# NOTE: This is a wrapper. Since Endee is an evolving open-source project,
# we wrap it to interpret its API. 
# If 'endee' is not installed, this class will simulate behavior or raise an error.

try:
    # Attempt to import Endee. 
    # Adjust this import based on the actual package name after installation.
    # e.g., import endee
    # from endee import EndeeClient
    pass
except ImportError:
    pass

class EndeeService:
    """
    A service layer to interact with the Endee Vector Database.
    This abstraction allows us to easy swap out logic if the Endee API changes.
    """

    def __init__(self, db_path: str):
        self.db_path = db_path
        self._ensure_db_dir()
        self.client = None
        self.collection = None
        self._connect()

    def _ensure_db_dir(self):
        if not os.path.exists(self.db_path):
            os.makedirs(self.db_path)

    def _connect(self):
        """
        Connects to the Endee database.
        """
        print(f"🔌 Connecting to Endee at {self.db_path}...")
        # TODO: Initialize actual Endee client here
        # self.client = EndeeClient(path=self.db_path)
        # self.collection = self.client.get_collection("default")
        
        # For now, we print a success message to simulate connection
        print("✅ Connected to Endee (Simulated)")

    def add_vectors(self, vectors: List[List[float]], metadatas: List[Dict], documents: List[str]):
        """
        Adds vectors and their associated metadata/documents to the database.
        """
        print(f"💾 Persisting {len(documents)} documents to Endee...")
        
        # TODO: Implement actual Endee insertion
        # This is where you would call:
        # self.collection.add(embeddings=vectors, metadatas=metadatas, documents=documents)
        
        # Simulation: writing to a JSON file to show persistence worked in a demo
        debug_file = os.path.join(self.db_path, "debug_dump.json")
        data = []
        if os.path.exists(debug_file):
            with open(debug_file, "r") as f:
                data = json.load(f)
        
        for i, doc in enumerate(documents):
            data.append({
                "doc": doc,
                "meta": metadatas[i],
                # "vector": vectors[i] # Omit vector from debug dump to save space
            })
            
        with open(debug_file, "w") as f:
            json.dump(data, f, indent=2)
            
        print(f"✅ Effectively saved {len(documents)} chunks.")

    def search(self, query_vector: List[float], top_k: int = 3) -> List[Dict]:
        """
        Searches for similar vectors.
        """
        print(f"🔍 Searching Endee for top {top_k} matches...")
        
        # TODO: Implement actual Endee query
        # results = self.collection.query(query_embeddings=[query_vector], n_results=top_k)
        
        # Simulation: Reading from debug dump and returning random or first few for demo
        debug_file = os.path.join(self.db_path, "debug_dump.json")
        if os.path.exists(debug_file):
            with open(debug_file, "r") as f:
                data = json.load(f)
                return data[:top_k] # Return first k for now
        
        return []

    def count(self) -> int:
        # TODO: Return actual count
        return 0
