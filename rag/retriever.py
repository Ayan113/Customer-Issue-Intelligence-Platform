from rag.ingest import get_collection, ingest_tickets


def retrieve_similar_tickets(ticket: str, category: str | None = None, limit: int = 3) -> list[dict]:
    ingest_tickets()
    collection = get_collection()

    where_filter = {"category": category} if category else None
    results = collection.query(
        query_texts=[ticket],
        n_results=limit,
        where=where_filter,
        include=["documents", "metadatas", "distances"],
    )

    similar_tickets = []
    documents = results.get("documents", [[]])[0]
    metadatas = results.get("metadatas", [[]])[0]
    distances = results.get("distances", [[]])[0]

    for document, metadata, distance in zip(documents, metadatas, distances):
        similar_tickets.append(
            {
                "ticket_id": metadata["ticket_id"],
                "ticket": document,
                "product": metadata["product"],
                "category": metadata["category"],
                "root_cause": metadata["root_cause"],
                "resolution": metadata["resolution"],
                "similarity_score": round(1 / (1 + distance), 3),
            }
        )

    return similar_tickets
