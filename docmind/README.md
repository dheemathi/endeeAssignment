# 🧠 DocMind: Autonomous Enterprise Knowledge Agent

![DocMind Banner](https://via.placeholder.com/1200x400?text=DocMind+AI+Agent)  
*(Replace with actual screenshot)*

**DocMind** is an intelligent, autonomous research agent that turns static documentation into actionable insights. Unlike traditional RAG chatbots, DocMind uses an **Agentic Workflow** to plan, research, and synthesize answers from your private data, stored securely in an **Endee** vector database.

---

## 🚀 Key Features

* **🕵️‍♂️ Autonomous Research**: Breaks down complex user queries into multi-step research plans.
* **📚 Dynamic Ingestion**: Automatically watches, chunks, and indexes PDFs and Text files.
* **🧠 Endee-Powered Memory**: Uses **Endee** Vector Database for efficient, local semantic storage.
* **🔗 Full Citations**: Every answer links back to the exact source document and page number.
* **🛡️ Privacy-First**: Runs locally with open-source models (Ollama, HuggingFace).

---

## 🛠️ Tech Stack

* **Language**: Python 3.10+
* **Vector Database**: [Endee](https://github.com/EndeeLabs/endee)
* **LLM Orchestration**: LangChain / LangGraph
* **LLM Engine**: Ollama (Mistral / Llama3)
* **Embedding Model**: `sentence-transformers/all-MiniLM-L6-v2`
* **API**: FastAPI
* **Frontend**: Streamlit / React (Optional)

---

## 🏗️ Architecture

```mermaid
graph LR
    User[User Question] --> Agent[Planning Agent]
    Agent --> |Tool Call| Endee[Endee Vector DB]
    Agent --> |Synthesis| LLM[Ollama Local]
    Endee --> |Context| Agent
    Docs[PDFs] --> Ingestion[Ingestion Pipeline]
    Ingestion --> Endee
```

---

## ⚡ Quick Start

### Prerequisites

* Python 3.10+
* [Ollama](https://ollama.com/) installed and running (`ollama run mistral`)

### Installation

1. **Clone the Repository**

    ```bash
    git clone https://github.com/yourusername/docmind.git
    cd docmind
    ```

2. **Install Dependencies**

    ```bash
    python -m venv venv
    source venv/bin/activate  # Windows: venv\Scripts\activate
    pip install -r requirements.txt
    ```

3. **Set Up Endee**
    * Ensure you have the Endee library installed (or the local fork as per instructions).

4. **Run the Ingestion**
    Place your PDFs in `data/docs/` and run:

    ```bash
    python -m ingestion.worker
    ```

5. **Start the Agent API**

    ```bash
    uvicorn api.main:app --reload
    ```

---

## 🎯 Usage

**Example Query:**
> "Compare the liability clauses in the Vendor Agreement vs the Service Terms."

**Agent Response:**
> "I will first retrieve the liability clause from the Vendor Agreement, then from the Service Terms, and comparing them...
>
> **Analysis:** The Vendor Agreement limits liability to $50k (Source: `vendor_agreement.pdf`, p.4), whereas the Service Terms have uncapped liability for IP infringement (Source: `service_terms.pdf`, p.12)."

---

## 🔮 Future Scope

* [ ] Add Web Search tool for hybrid internal/external research.
* [ ] Implement GraphRAG for better entity relationship understanding.
* [ ] Deploy via Docker Compose for enterprise usage.

---
*Built with ❤️ by [Your Name] for the EndeeLabs Hackathon/Project.*
