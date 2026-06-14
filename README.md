# Customer Issue Intelligence Platform

Customer Issue Intelligence Platform is a production-inspired AI engineering project for analyzing customer support tickets. It classifies new issues, retrieves similar historical incidents with RAG, generates root-cause analysis, recommends troubleshooting steps, and presents support analytics in a Streamlit dashboard.

The project is intentionally simple enough for an AI Engineering Intern to explain end to end while still reflecting real enterprise AI patterns used in support operations.

## Key Features

- Ticket categorization across support issue types.
- Similar ticket retrieval using ChromaDB and local embeddings.
- Root-cause analysis and resolution recommendations.
- Executive summaries for support leads and managers.
- FastAPI backend with a single analysis endpoint.
- Streamlit dashboard with KPIs, charts, search, and AI analysis viewer.
- Offline fallback mode for demos without an LLM API key.
- Dockerfile for containerized API deployment.

## Tech Stack

- Backend: FastAPI
- Workflow orchestration: LangGraph
- LLM integration: LangChain with an OpenAI-compatible chat model
- RAG: ChromaDB with local sentence-transformer embeddings
- Dataset: synthetic local JSON support tickets
- Dashboard: Streamlit, Pandas, Plotly
- Deployment: Docker
- Tests: pytest

## Architecture Overview

```text
Customer Ticket
  -> FastAPI
  -> LangGraph workflow
  -> Ticket analysis
  -> ChromaDB retrieval
  -> Insight generation
  -> API response and dashboard view
```

See [docs/architecture.md](docs/architecture.md) for Mermaid diagrams covering the system architecture, request flow, LangGraph workflow, and RAG pipeline.

## Project Structure

```text
customer-issue-intelligence-platform/
  app/                  FastAPI application
  graph/                LangGraph workflow
  rag/                  ChromaDB ingestion and retrieval
  llm/                  LLM wrapper and offline fallback logic
  dashboard/            Streamlit dashboard
  data/                 Synthetic support ticket dataset
  docs/                 Additional documentation
  tests/                pytest test suite
  Dockerfile            API container definition
  requirements.txt      Python dependencies
  PROJECT_EXPLANATION.md
  DEMO_GUIDE.md
  RELEASE_CHECKLIST.md
```

## Setup

Use Python 3.11. The Dockerfile also uses Python 3.11.

```bash
cd customer-issue-intelligence-platform
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python -m rag.ingest
```

The first ingestion run may download the local embedding model.

## Environment Variables

The project works without an API key by using offline fallback logic. To use an OpenAI-compatible LLM, set:

```bash
OPENAI_API_KEY=your-api-key
OPENAI_MODEL=gpt-4o-mini
OPENAI_BASE_URL=https://api.openai.com/v1
```

`OPENAI_BASE_URL` is optional when using the default OpenAI endpoint. Do not commit `.env` files.

## Offline Fallback Mode

If `OPENAI_API_KEY` is not set, the application still returns a complete analysis. Offline mode uses:

- Keyword-based category and product detection.
- Category-specific support playbooks.
- Similar-ticket retrieval evidence from ChromaDB.
- Detailed root-cause, recommendation, escalation, and executive-summary text.

This keeps demos reliable while making the offline response feel support-ready.

## Running the API

```bash
uvicorn app.main:app --reload
```

Open the interactive API docs:

```text
http://localhost:8000/docs
```

Health check:

```bash
curl http://localhost:8000/health
```

Analyze a ticket:

```bash
curl -X POST "http://localhost:8000/analyze-ticket" \
  -H "Content-Type: application/json" \
  -d '{"ticket": "Battery drains quickly after firmware update on my wireless headphones"}'
```

## Running the Dashboard

Start FastAPI in one terminal, then run:

```bash
streamlit run dashboard/dashboard.py
```

Open:

```text
http://localhost:8501
```

## Running Tests

```bash
pytest
```

## Docker

```bash
docker build -t customer-issue-intelligence-platform .
docker run -p 8000:8000 --env-file .env customer-issue-intelligence-platform
```

The Docker image runs the FastAPI backend. Run the Streamlit dashboard locally for the demo UI.

## API Contract

`POST /analyze-ticket`

Request:

```json
{
  "ticket": "Battery drains quickly after firmware update on my wireless headphones"
}
```

Response:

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

## Screenshots

Add screenshots before publishing or presenting:

- Dashboard overview: `docs/screenshots/dashboard-overview.png`
- AI analysis viewer: `docs/screenshots/ai-analysis-viewer.png`
- FastAPI docs: `docs/screenshots/fastapi-docs.png`

See [docs/screenshots/README.md](docs/screenshots/README.md) for screenshot guidance.

## Privacy Considerations

- The included dataset is synthetic and contains no real customer records.
- Do not commit `.env` files, API keys, customer exports, or production support tickets.
- For real deployments, add authentication, audit logging, access controls, and data-retention policies.
- Review generated summaries before using them in customer-facing communication.

## Deployment Considerations

- Use Docker for repeatable API deployment.
- Persist ChromaDB storage outside the container in production.
- Configure environment variables through the deployment platform, not source control.
- Add observability, request logging, and error monitoring before production use.
- Add authentication before exposing the API outside a trusted network.

## Demo Materials

- [PROJECT_EXPLANATION.md](PROJECT_EXPLANATION.md): detailed technical walkthrough.
- [DEMO_GUIDE.md](DEMO_GUIDE.md): demo scenarios and manager Q&A.
- [RELEASE_CHECKLIST.md](RELEASE_CHECKLIST.md): pre-release audit checklist.
