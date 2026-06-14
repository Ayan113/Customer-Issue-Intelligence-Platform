# Architecture

This document summarizes the project architecture for review, demo, and maintenance.

## System Architecture

```mermaid
flowchart LR
    User[Support Agent or Manager]
    Dashboard[Streamlit Dashboard]
    API[FastAPI Backend]
    Graph[LangGraph Workflow]
    LLM[LLM Layer or Offline Fallback]
    Retriever[ChromaDB Retriever]
    Data[Synthetic Ticket Dataset]
    VectorStore[(ChromaDB Vector Store)]

    User --> Dashboard
    User --> API
    Dashboard --> API
    API --> Graph
    Graph --> LLM
    Graph --> Retriever
    Retriever --> VectorStore
    Data --> VectorStore
    Graph --> API
    API --> Dashboard
```

## Request Flow

```mermaid
sequenceDiagram
    participant User as User
    participant API as FastAPI
    participant Graph as LangGraph
    participant Analyze as Analyze Ticket
    participant Retrieve as Retrieve Similar Tickets
    participant Generate as Generate Insights
    participant Chroma as ChromaDB

    User->>API: POST /analyze-ticket
    API->>Graph: Invoke workflow
    Graph->>Analyze: Classify category and product
    Analyze-->>Graph: category, product
    Graph->>Retrieve: Search similar tickets
    Retrieve->>Chroma: Vector search
    Chroma-->>Retrieve: Top matching tickets
    Retrieve-->>Graph: similar_tickets
    Graph->>Generate: Generate root cause and recommendation
    Generate-->>Graph: insights
    Graph-->>API: completed analysis
    API-->>User: JSON response
```

## LangGraph Workflow

```mermaid
flowchart TD
    A[Analyze Ticket] --> B[Retrieve Similar Tickets]
    B --> C[Generate Insights]
    C --> D[END]
```

The graph is intentionally limited to three nodes. It does not use agents, planning loops, memory systems, or reflection.

## RAG Pipeline

```mermaid
flowchart LR
    Tickets[data/tickets.json]
    Documents[Ticket Documents]
    Embeddings[Local Embeddings]
    Chroma[(ChromaDB)]
    Query[New Support Ticket]
    QueryEmbedding[Query Embedding]
    Results[Similar Tickets]
    Insight[Generated Insights]

    Tickets --> Documents
    Documents --> Embeddings
    Embeddings --> Chroma
    Query --> QueryEmbedding
    QueryEmbedding --> Chroma
    Chroma --> Results
    Results --> Insight
```

## Runtime Notes

- `data/tickets.json` is the source dataset.
- `python -m rag.ingest` creates the local ChromaDB index.
- `data/chroma_db/` is generated locally and excluded from Git.
- The application can run with an OpenAI-compatible LLM or deterministic offline fallback logic.
