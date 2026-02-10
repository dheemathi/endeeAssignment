import os
import glob
from typing import List
from langchain_community.document_loaders import PyPDFLoader, TextLoader, DirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from sentence_transformers import SentenceTransformer
from core.config import settings
from services.endee_service import EndeeService

# Initialize Service and Model once (Singleton-ish)
endee = EndeeService(db_path=settings.ENDEE_DB_PATH)
embedding_model = SentenceTransformer('all-MiniLM-L6-v2') 
# This model outputs 384-dimensional vectors

def load_documents(directory: str) -> List:
    """
    Loads documents from the specified directory. 
    Supports PDF and TXT.
    """
    documents = []
    
    # Load PDFs
    pdf_loader = DirectoryLoader(directory, glob="**/*.pdf", loader_cls=PyPDFLoader)
    documents.extend(pdf_loader.load())
    
    # Load TXTs
    txt_loader = DirectoryLoader(directory, glob="**/*.txt", loader_cls=TextLoader)
    documents.extend(txt_loader.load())
    
    print(f"📄 Loaded {len(documents)} documents from {directory}")
    return documents

def split_documents(documents: List):
    """
    Splits documents into smaller chunks for embedding.
    """
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        add_start_index=True
    )
    chunks = splitter.split_documents(documents)
    print(f"🧩 Split into {len(chunks)} chunks.")
    return chunks

def embed_and_index(chunks: List):
    """
    Generates embeddings and indexes them into Endee.
    """
    if not chunks:
        print("⚠️ No chunks to index.")
        return

    texts = [chunk.page_content for chunk in chunks]
    metadatas = [chunk.metadata for chunk in chunks]
    
    # Generate Embeddings
    print(f"🧠 Generating embeddings for {len(texts)} chunks...")
    embeddings = embedding_model.encode(texts).tolist()
    
    # Save to Endee
    endee.add_vectors(embeddings, metadatas, texts)

def run_ingestion():
    """
    Main entry point for ingestion.
    """
    docs_dir = "./data/docs"
    if not os.path.exists(docs_dir):
        os.makedirs(docs_dir)
        print(f"⚠️ Created missing directory: {docs_dir}")
        print("ℹ️ Please place PDF or TXT files there and re-run.")
        return

    print("🚀 Starting Ingestion Pipeline...")
    raw_docs = load_documents(docs_dir)
    if not raw_docs:
        print("⚠️ No documents found. creating a dummy file for test.")
        with open(os.path.join(docs_dir, "welcome.txt"), "w") as f:
            f.write("Welcome to DocMind. This is a sample document to test the Endee vector database ingestion.\nDocMind is an Agentic RAG system.")
        raw_docs = load_documents(docs_dir)

    chunks = split_documents(raw_docs)
    embed_and_index(chunks)
    print("✅ Ingestion Complete!")

if __name__ == "__main__":
    run_ingestion()
