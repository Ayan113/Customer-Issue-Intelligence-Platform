import json
from pathlib import Path

import chromadb
from chromadb.config import Settings
from chromadb.utils import embedding_functions


BASE_DIR = Path(__file__).resolve().parents[1]
DATA_PATH = BASE_DIR / "data" / "tickets.json"
CHROMA_PATH = BASE_DIR / "data" / "chroma_db"
COLLECTION_NAME = "support_tickets"


def get_embedding_function():
    return embedding_functions.SentenceTransformerEmbeddingFunction(
        model_name="all-MiniLM-L6-v2"
    )


def get_collection():
    client = chromadb.PersistentClient(
        path=str(CHROMA_PATH),
        settings=Settings(anonymized_telemetry=False),
    )
    return client.get_or_create_collection(
        name=COLLECTION_NAME,
        embedding_function=get_embedding_function(),
        metadata={"description": "Historical customer support tickets"},
    )


def load_tickets() -> list[dict]:
    with DATA_PATH.open("r", encoding="utf-8") as file:
        return json.load(file)


def ticket_to_document(ticket: dict) -> str:
    return (
        f"Product: {ticket['product']}. "
        f"Category: {ticket['category']}. "
        f"Issue: {ticket['ticket']}. "
        f"Root Cause: {ticket['root_cause']}. "
        f"Resolution: {ticket['resolution']}."
    )


def ingest_tickets(force: bool = False) -> int:
    tickets = load_tickets()
    collection = get_collection()

    if not force and collection.count() >= len(tickets):
        return collection.count()

    if force and collection.count() > 0:
        collection.delete(ids=[ticket["id"] for ticket in tickets])

    collection.upsert(
        ids=[ticket["id"] for ticket in tickets],
        documents=[ticket_to_document(ticket) for ticket in tickets],
        metadatas=[
            {
                "ticket_id": ticket["id"],
                "product": ticket["product"],
                "category": ticket["category"],
                "root_cause": ticket["root_cause"],
                "resolution": ticket["resolution"],
            }
            for ticket in tickets
        ],
    )
    return collection.count()


if __name__ == "__main__":
    count = ingest_tickets(force=True)
    print(f"Ingested {count} tickets into ChromaDB.")
