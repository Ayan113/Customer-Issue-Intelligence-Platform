# API Usage

## Health Check

```bash
curl http://localhost:8000/health
```

Expected response:

```json
{
  "status": "ok"
}
```

## Analyze Ticket

```bash
curl -X POST "http://localhost:8000/analyze-ticket" \
  -H "Content-Type: application/json" \
  -d '{"ticket": "My TV screen flickers after the latest firmware update"}'
```

Expected response fields:

- `category`: predicted issue category
- `product`: predicted product type
- `root_cause`: likely cause
- `recommendation`: support troubleshooting steps
- `executive_summary`: short business-friendly summary
- `similar_tickets`: top historical tickets retrieved from ChromaDB
