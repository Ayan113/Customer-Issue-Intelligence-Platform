# Demo Guide

## Demo Setup

Run the API:

```bash
uvicorn app.main:app --reload
```

Run the dashboard in another terminal:

```bash
streamlit run dashboard/dashboard.py
```

Open:

- API docs: `http://localhost:8000/docs`
- Dashboard: `http://localhost:8501`

## Scenario 1: Battery Issue After Firmware Update

Input:

```text
Battery drains quickly after firmware update on my wireless headphones.
```

Expected output:

- Category: `Battery Issues`
- Product: `Headphones`
- Similar tickets: 3 retrieved historical cases
- Root cause: power-management or firmware-related battery drain
- Recommendation: collect firmware version, charging pattern, and apply troubleshooting steps

What to say:

"This shows how the platform turns a short customer complaint into a structured support response. It classifies the issue, retrieves similar tickets, and generates a root-cause explanation with recommended next steps."

## Scenario 2: Smart TV Firmware-Related Display Flicker

Input:

```text
TV screen flickers when using HDMI after the latest update.
```

Expected output:

- Category: `Firmware Issues`
- Product: `Smart TV`
- Similar tickets: firmware-related Smart TV historical cases
- Root cause: firmware installation, version mismatch, or compatibility behavior introduced by an update
- Recommendation: confirm firmware version, retry update on a stable connection, and escalate repeated failures on the same build

What to say:

"This scenario demonstrates that the offline fallback prioritizes update-related language as a firmware issue. RAG then connects the current ticket to similar firmware incidents instead of starting from a blank page."

## Scenario 3: Login Failure on Gaming Device

Input:

```text
I cannot sign in to my account on the gaming console after resetting my password.
```

Expected output:

- Category: `Login Problems`
- Product: `Gaming Device`
- Similar tickets: login, account, or token-related cases
- Root cause: authentication token, cached credentials, two-factor validation, or account sync
- Recommendation: reset password, clear cache, check service status, and escalate if entitlement issues persist

What to say:

"This scenario is useful for managers because it shows operational value beyond hardware issues. The platform can also assist with account and service-support workflows."

## Architecture Explanation

Use this explanation during the walkthrough:

"The architecture is intentionally simple. FastAPI receives the ticket and invokes a LangGraph workflow. The graph has three nodes: analyze the ticket, retrieve similar tickets, and generate insights. ChromaDB stores embeddings of historical synthetic tickets. The LLM layer uses an OpenAI-compatible model when configured, and a deterministic fallback when offline."

## Business Value Explanation

The platform helps support teams:

- Reduce manual search time.
- Standardize troubleshooting responses.
- Identify recurring product issues.
- Give managers visibility into support trends.
- Ground AI responses in historical ticket evidence.

## Common Manager Questions

### Is this production ready?

It is production-inspired and demo-ready, but a real production release would need authentication, monitoring, audit logging, real ticket-system integration, and formal evaluation.

### Why use RAG?

RAG lets the system retrieve similar historical tickets before generating an answer. This makes responses more grounded and easier for support agents to verify.

### Why use LangGraph?

LangGraph makes the workflow explicit and easy to explain. This project uses only three nodes, so orchestration is clear without adding unnecessary agent complexity.

### Why is there an offline fallback?

The fallback keeps demos reliable without requiring an API key. It uses support playbooks and retrieval evidence so offline results still feel practical and manager-ready.

### What would be improved next?

The next production steps would be authentication, feedback collection, retrieval evaluation, real support-ticket ingestion, monitoring, and human approval for customer-facing responses.
