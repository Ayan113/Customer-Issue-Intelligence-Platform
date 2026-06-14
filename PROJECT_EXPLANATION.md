# Customer Issue Intelligence Platform - Project Explanation

## 1. Problem Statement

Customer support teams receive many tickets across products such as smart TVs, headphones, cameras, and gaming devices. Many issues repeat, but support agents often need to manually search past cases, identify patterns, and decide the next troubleshooting step.

This project solves that problem by building an AI-powered support intelligence platform. A user enters a support ticket, and the system categorizes the issue, retrieves similar historical tickets, generates a likely root cause, recommends a resolution, and summarizes the situation for a support team.

## 2. Real Business Value

Support teams benefit because the platform helps them:

- Reduce repeated manual investigation.
- Find similar historical cases quickly.
- Improve consistency in support responses.
- Detect common issue categories and product trends.
- Give managers a dashboard view of issue volume and recurring problems.

For consumer electronics, gaming, audio, camera, and technology support environments, this can improve response time and help teams notice product quality patterns earlier.

## 3. Why AI Is Needed

Traditional rule-based systems work well when issue text follows predictable keywords. Real customer tickets are messy. Customers may describe the same issue in different ways:

- "Battery dies fast"
- "Power drops overnight"
- "Headphones lose charge after update"

AI helps because language models and embeddings can understand semantic similarity, not only exact keyword matches. This allows the system to connect new tickets with older tickets that mean the same thing even when the wording is different.

## 4. Why RAG Was Chosen

RAG means Retrieval-Augmented Generation. The system first retrieves relevant historical tickets, then uses those tickets as context for generating an answer.

RAG was chosen because it keeps AI responses grounded in local support history. Instead of asking an LLM to answer from general knowledge only, the system gives it similar tickets, known root causes, and previous resolutions. This makes responses more useful and easier to defend in a technical review.

## 5. Why LangGraph Was Chosen

LangGraph was chosen to make the workflow clear and controlled. This project uses only three nodes:

1. Analyze Ticket
2. Retrieve Similar Tickets
3. Generate Insights

This is intentionally simple. It shows workflow orchestration without creating complex agents, memory systems, planning loops, or multi-agent behavior.

## 6. Why FastAPI Was Chosen

FastAPI was chosen because it is simple, modern, and production-friendly. It provides:

- Clean API endpoint definitions.
- Automatic request validation with Pydantic.
- Interactive API docs at `/docs`.
- Good performance for Python services.

For this project, FastAPI acts as the backend layer that receives customer tickets and returns AI analysis.

## 7. Why ChromaDB Was Chosen

ChromaDB was chosen because it is easy to run locally and works well for small-to-medium RAG projects. It stores embeddings for historical tickets and performs vector search to find similar cases.

This avoids external vector database setup and keeps the project easy to explain during a walkthrough.

## 8. Why Streamlit Was Chosen

Streamlit was chosen because it allows fast dashboard development in Python. It is ideal for prototypes, internal AI tools, and intern projects because it keeps the dashboard readable and avoids heavy frontend complexity.

The dashboard shows ticket KPIs, category charts, product charts, trend charts, ticket search, and live AI analysis.

## 9. End-to-End Workflow

```text
User Ticket
  -> FastAPI
  -> LangGraph
  -> Analyze Ticket node
  -> Retrieve Similar Tickets node
  -> ChromaDB Retriever
  -> Generate Insights node
  -> LLM or rule-based fallback
  -> API Response
  -> Streamlit Dashboard
```

Step-by-step:

1. A user submits a ticket to `POST /analyze-ticket`.
2. FastAPI validates the request body.
3. LangGraph starts the workflow.
4. The first node predicts category and product.
5. The second node retrieves similar tickets from ChromaDB.
6. The third node generates root cause, recommendation, and summary.
7. FastAPI returns a structured JSON response.

## 10. Folder Structure Explanation

```text
app/
```

Contains the FastAPI backend entry point.

```text
graph/
```

Contains the LangGraph workflow.

```text
rag/
```

Contains ticket ingestion and retrieval code for ChromaDB.

```text
llm/
```

Contains the LLM integration and fallback AI logic.

```text
dashboard/
```

Contains the Streamlit dashboard.

```text
data/
```

Stores the synthetic ticket dataset and generated ChromaDB files.

```text
docs/
```

Stores extra project documentation.

```text
tests/
```

Stores simple tests for core behavior.

## 11. File-by-File Explanation

### app/main.py

Purpose: Defines the FastAPI application and API endpoints.

Inputs: HTTP requests, especially JSON payloads containing a customer ticket.

Outputs: JSON responses with category, product, root cause, recommendation, executive summary, and similar tickets.

Why it exists: It is the backend interface that other systems or the dashboard can call.

### app/__init__.py

Purpose: Marks `app` as a Python package.

Inputs: None.

Outputs: None.

Why it exists: It allows Python imports such as `from app.main import app`.

### graph/workflow.py

Purpose: Defines the LangGraph workflow with three nodes.

Inputs: A ticket string inside the graph state.

Outputs: A completed state containing classification, retrieved tickets, and generated insights.

Why it exists: It keeps the AI workflow explicit and easy to explain.

### graph/__init__.py

Purpose: Marks `graph` as a Python package.

Inputs: None.

Outputs: None.

Why it exists: It supports clean imports.

### rag/ingest.py

Purpose: Loads `data/tickets.json`, converts tickets into documents, embeds them, and stores them in ChromaDB.

Inputs: The local ticket dataset.

Outputs: A ChromaDB collection containing searchable ticket embeddings.

Why it exists: RAG needs historical tickets to be embedded before retrieval can work.

### rag/retriever.py

Purpose: Searches ChromaDB for tickets similar to the new customer issue.

Inputs: Ticket text, optional category filter, and result limit.

Outputs: A list of similar ticket dictionaries.

Why it exists: This is the retrieval step in RAG.

### rag/__init__.py

Purpose: Marks `rag` as a Python package.

Inputs: None.

Outputs: None.

Why it exists: It supports clean imports.

### llm/model.py

Purpose: Handles category prediction and insight generation.

Inputs: Ticket text, category, product, and retrieved similar tickets.

Outputs: Category, product, root cause, recommendation, and executive summary.

Why it exists: It separates AI logic from API and workflow code.

Important design choice: If `OPENAI_API_KEY` is unavailable, the file uses deterministic fallback logic. The fallback combines keyword categorization, category-specific support playbooks, and retrieved-ticket evidence so the demo remains detailed and reliable without paid LLM access.

### llm/__init__.py

Purpose: Marks `llm` as a Python package.

Inputs: None.

Outputs: None.

Why it exists: It supports clean imports.

### dashboard/dashboard.py

Purpose: Builds the Streamlit analytics dashboard.

Inputs: Local ticket data and optional live API responses from FastAPI.

Outputs: KPI cards, charts, ticket search table, AI analysis viewer, and executive summary.

Why it exists: Support managers need a visual way to inspect issue trends and test AI analysis.

### dashboard/__init__.py

Purpose: Marks `dashboard` as a Python package.

Inputs: None.

Outputs: None.

Why it exists: It supports clean imports.

### data/tickets.json

Purpose: Stores synthetic historical support tickets.

Inputs: None during normal app runtime.

Outputs: Ticket records used by ingestion, retrieval, tests, and dashboard analytics.

Why it exists: The project needs local data to simulate an enterprise support history.

### docs/API_USAGE.md

Purpose: Shows simple examples for calling the API.

Inputs: None.

Outputs: Documentation for users and reviewers.

Why it exists: It makes endpoint testing easier during a demo.

### docs/architecture.md

Purpose: Documents the system architecture with Mermaid diagrams.

Inputs: None.

Outputs: Architecture diagrams for the system, request flow, LangGraph workflow, and RAG pipeline.

Why it exists: It helps reviewers quickly understand how the backend, workflow, retrieval layer, and dashboard fit together.

### docs/screenshots/README.md

Purpose: Explains where presentation screenshots should be placed.

Inputs: None.

Outputs: Screenshot naming guidance and privacy reminders.

Why it exists: It prepares the repository for a polished GitHub or manager demo without committing placeholder images.

### tests/test_rules.py

Purpose: Tests rule-based categorization and insight generation.

Inputs: Example ticket strings.

Outputs: Test pass or fail result.

Why it exists: It verifies the local fallback behavior, including richer offline summaries that use retrieval context.

### tests/test_api.py

Purpose: Tests the FastAPI health endpoint.

Inputs: A test HTTP request.

Outputs: Test pass or fail result.

Why it exists: It confirms the API app can be imported and respond to a simple request.

### pytest.ini

Purpose: Configures pytest to include the project root on the Python import path.

Inputs: Used automatically when `pytest` runs.

Outputs: Reliable imports for local packages such as `app`, `llm`, `rag`, and `graph`.

Why it exists: It makes tests run consistently from the project root.

### requirements.txt

Purpose: Lists Python dependencies.

Inputs: Used by `pip install`.

Outputs: Installed Python packages.

Why it exists: It makes the environment reproducible.

### .python-version

Purpose: Pins the recommended local Python version to 3.11.

Inputs: Used by version managers such as pyenv.

Outputs: A consistent Python runtime choice for local development.

Why it exists: Some AI and vector database dependencies may lag behind the newest Python releases, so Python 3.11 is a safer review environment.

### .env.example

Purpose: Shows the environment variables supported by the project without storing real secrets.

Inputs: Copied by developers to `.env` when local configuration is needed.

Outputs: A safe template for API configuration.

Why it exists: It documents configuration while keeping real credentials out of source control.

### Dockerfile

Purpose: Defines a container image for the FastAPI backend.

Inputs: Project files and `requirements.txt`.

Outputs: A runnable Docker image.

Why it exists: It demonstrates deployment readiness without using Kubernetes or complex infrastructure.

### .dockerignore

Purpose: Excludes unnecessary local files from the Docker image.

Inputs: Docker build context.

Outputs: Smaller, cleaner Docker build context.

Why it exists: It prevents cache files, virtual environments, and local secrets from being copied into the image.

### .gitignore

Purpose: Excludes generated local files from version control.

Inputs: Used by Git.

Outputs: Cleaner project history without virtual environments, caches, local Chroma files, or secrets.

Why it exists: It keeps the submitted project focused on source code, data, and documentation.

### README.md

Purpose: Provides setup, run, test, and usage instructions.

Inputs: None.

Outputs: Developer-facing documentation.

Why it exists: It helps reviewers run and understand the project quickly.

### DEMO_GUIDE.md

Purpose: Provides a structured manager demo script.

Inputs: None.

Outputs: Demo scenarios, expected outputs, business value explanation, and common Q&A.

Why it exists: It helps the project owner present the system confidently.

### RELEASE_CHECKLIST.md

Purpose: Records the pre-release audit status.

Inputs: Results from repository cleanup, security checks, dependency checks, tests, and documentation review.

Outputs: A checklist of release readiness items.

Why it exists: It makes the GitHub push reviewable and repeatable.

### PROJECT_EXPLANATION.md

Purpose: Explains the project for a technical manager walkthrough.

Inputs: None.

Outputs: Presentation-ready documentation.

Why it exists: It helps the intern explain every technical decision and workflow.

## 12. API Explanation

### GET /health

Purpose: Confirms that the backend is running.

Input: No request body.

Output:

```json
{
  "status": "ok"
}
```

Why it exists: Health checks are common in backend services and useful during demos.

### POST /analyze-ticket

Purpose: Analyzes a new support ticket.

Input:

```json
{
  "ticket": "Battery drains quickly after firmware update on my wireless headphones"
}
```

Output:

```json
{
  "category": "Battery Issues",
  "product": "Headphones",
  "root_cause": "...",
  "recommendation": "...",
  "executive_summary": "...",
  "similar_tickets": []
}
```

Why it exists: This is the main AI endpoint used by the dashboard or any support tool.

## 13. LangGraph Explanation

The graph has exactly three nodes.

### Node 1: Analyze Ticket

Purpose: Predicts product and issue category.

Input: Raw ticket text.

Output: `category` and `product`.

Why it exists: The rest of the workflow needs structured labels.

### Node 2: Retrieve Similar Tickets

Purpose: Searches historical tickets using vector similarity.

Input: Ticket text and predicted category.

Output: Top similar historical tickets.

Why it exists: Similar tickets provide grounded context for the final response.

### Node 3: Generate Insights

Purpose: Produces root cause, recommendation, and executive summary.

Input: Original ticket, category, product, and similar tickets.

Output: Final AI analysis.

Why it exists: It turns retrieved support history into useful support guidance.

## 14. RAG Pipeline Explanation

### Chunking

Each support ticket is short, so each ticket is treated as one chunk. A ticket document includes product, category, issue text, root cause, and resolution.

### Embeddings

The system uses a local sentence-transformer embedding model: `all-MiniLM-L6-v2`. Embeddings convert ticket text into numeric vectors that capture meaning.

### Vector Search

ChromaDB stores the ticket vectors. When a new ticket arrives, ChromaDB compares its vector against stored vectors and returns the closest matches.

### Retrieval

The retriever returns the top similar tickets. The project also filters by category when available, which makes results more focused.

### Generation

The generation step uses retrieved tickets as context. If an API key is available, an OpenAI-compatible LLM generates the answer through LangChain. If not, deterministic fallback logic generates a detailed demo response using category playbooks, escalation guidance, and evidence from similar tickets.

## 15. Interview Questions and Answers

1. What problem does this project solve?
Answer: It helps support teams analyze tickets, find similar incidents, identify root causes, and recommend resolutions faster.

2. Why did you use FastAPI?
Answer: FastAPI is simple, fast, supports automatic validation, and provides interactive API documentation.

3. What is RAG?
Answer: RAG stands for Retrieval-Augmented Generation. It retrieves relevant data first and then uses that context to generate a grounded answer.

4. Why is RAG useful for support tickets?
Answer: It allows the AI to use historical incidents instead of relying only on general model knowledge.

5. What is ChromaDB?
Answer: ChromaDB is a vector database that stores embeddings and supports similarity search.

6. What are embeddings?
Answer: Embeddings are numeric vector representations of text that capture semantic meaning.

7. Why use local embeddings?
Answer: Local embeddings keep setup simple, reduce external dependencies, and make the project easier to demo.

8. What is LangGraph?
Answer: LangGraph is a library for building controlled workflows around LLM applications.

9. Why not use a multi-agent system?
Answer: The problem does not require multiple agents. A simple three-step workflow is easier to explain and maintain.

10. What are the three LangGraph nodes?
Answer: Analyze Ticket, Retrieve Similar Tickets, and Generate Insights.

11. What does the Analyze Ticket node do?
Answer: It predicts the ticket category and product.

12. What does the Retrieve Similar Tickets node do?
Answer: It searches ChromaDB for similar historical tickets.

13. What does the Generate Insights node do?
Answer: It creates root cause, recommendation, and executive summary.

14. What happens if no OpenAI API key is provided?
Answer: The project uses deterministic fallback logic with support playbooks and retrieval evidence so the demo still works.

15. Why is the fallback useful?
Answer: It makes the project reliable for local testing and presentations while still producing detailed, manager-friendly analysis.

16. What is the main API endpoint?
Answer: `POST /analyze-ticket`.

17. What does `POST /analyze-ticket` receive?
Answer: A JSON body with one field called `ticket`.

18. What does `POST /analyze-ticket` return?
Answer: Category, product, root cause, recommendation, executive summary, and similar tickets.

19. Why use Pydantic?
Answer: Pydantic validates request and response data clearly.

20. Why use Streamlit?
Answer: Streamlit makes it easy to build a clean analytics dashboard in Python.

21. What dashboard metrics are shown?
Answer: Total tickets, number of categories, number of products, issue distribution, product distribution, and trends.

22. What is vector similarity?
Answer: It measures how close two embeddings are in vector space.

23. Why treat each ticket as one chunk?
Answer: Tickets are short enough that splitting them would add complexity without much benefit.

24. What is the role of `requirements.txt`?
Answer: It lists dependencies needed to install and run the project.

25. What is Docker used for?
Answer: Docker packages the backend so it can run consistently across environments.

26. What is the dataset?
Answer: A local synthetic JSON file with 224 realistic support tickets.

27. Why synthetic data?
Answer: It avoids privacy issues and still demonstrates realistic support workflows.

28. How would you improve this project in production?
Answer: Add authentication, logging, monitoring, human feedback, stronger evaluation, and real support data connectors.

29. How would you evaluate retrieval quality?
Answer: Measure whether returned tickets match the correct category, product, and known similar incidents.

30. How would you reduce hallucination?
Answer: Use RAG context, structured prompts, JSON responses, validation, and human review for high-risk cases.

## 16. Manager Demo Script

### Step 1: Start With Business Problem

Say: "Support teams receive repeated product issues across many devices. This project helps them classify tickets, retrieve similar cases, and produce consistent troubleshooting guidance."

Show: The README and the dashboard title.

### Step 2: Show the Dataset

Say: "The project uses 224 synthetic support tickets covering smart TVs, headphones, cameras, and gaming devices."

Show: `data/tickets.json`.

### Step 3: Explain the Architecture

Say: "The architecture is intentionally simple. FastAPI receives a ticket, LangGraph controls the three-step AI workflow, ChromaDB retrieves similar tickets, and the LLM layer generates the final insight."

Show: The workflow diagram in this file.

### Step 4: Show the API

Say: "The main endpoint is `POST /analyze-ticket`. It accepts a ticket and returns structured AI analysis."

Show: FastAPI docs at `http://localhost:8000/docs`.

### Step 5: Run a Ticket Analysis

Use this example:

```json
{
  "ticket": "Battery drains quickly after firmware update on my wireless headphones"
}
```

Say: "The response includes a category, product, likely root cause, recommendation, executive summary, and similar tickets."

### Step 6: Explain LangGraph

Say: "I used LangGraph only for orchestration. There are no agents or loops. The graph has Analyze, Retrieve, and Generate nodes."

Show: `graph/workflow.py`.

### Step 7: Explain RAG

Say: "Each historical ticket is embedded and stored in ChromaDB. A new ticket is embedded, compared against stored vectors, and the closest matches are returned."

Show: `rag/ingest.py` and `rag/retriever.py`.

### Step 8: Show the Dashboard

Say: "The dashboard is for support managers. It shows volume, issue categories, products, trends, search, and a live AI analysis viewer."

Show: Streamlit dashboard.

### Step 9: Explain Business Value

Say: "This reduces support investigation time, improves consistency, and helps managers detect recurring issues across products."

### Step 10: Answer Common Manager Questions

Question: "Is this production ready?"

Answer: "It is production-inspired but simplified for an intern project. Production additions would include authentication, observability, real data ingestion, stronger evaluation, and human approval workflows."

Question: "Why did you avoid microservices?"

Answer: "The project goal is clear and small enough for one backend service. A monolithic structure is simpler to explain and maintain."

Question: "Why should we trust the AI response?"

Answer: "The response is grounded with retrieved historical tickets. The API also returns those tickets so a support agent can inspect the evidence."

Question: "What would you improve next?"

Answer: "I would add feedback buttons, retrieval evaluation, user authentication, and real ticket system integration."
