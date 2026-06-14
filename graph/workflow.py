from typing import TypedDict

from langgraph.graph import END, StateGraph

from llm.model import categorize_ticket, generate_ticket_insights
from rag.retriever import retrieve_similar_tickets


class TicketState(TypedDict):
    ticket: str
    category: str
    product: str
    similar_tickets: list[dict]
    root_cause: str
    recommendation: str
    executive_summary: str


def analyze_ticket_node(state: TicketState) -> TicketState:
    analysis = categorize_ticket(state["ticket"])
    return {**state, **analysis}


def retrieve_similar_tickets_node(state: TicketState) -> TicketState:
    similar_tickets = retrieve_similar_tickets(state["ticket"], category=state["category"], limit=3)
    return {**state, "similar_tickets": similar_tickets}


def generate_insights_node(state: TicketState) -> TicketState:
    insights = generate_ticket_insights(
        ticket=state["ticket"],
        category=state["category"],
        product=state["product"],
        similar_tickets=state["similar_tickets"],
    )
    return {**state, **insights}


def build_graph():
    graph = StateGraph(TicketState)
    graph.add_node("analyze_ticket", analyze_ticket_node)
    graph.add_node("retrieve_similar_tickets", retrieve_similar_tickets_node)
    graph.add_node("generate_insights", generate_insights_node)

    graph.set_entry_point("analyze_ticket")
    graph.add_edge("analyze_ticket", "retrieve_similar_tickets")
    graph.add_edge("retrieve_similar_tickets", "generate_insights")
    graph.add_edge("generate_insights", END)

    return graph.compile()


ticket_graph = build_graph()


def analyze_customer_ticket(ticket: str) -> dict:
    initial_state: TicketState = {
        "ticket": ticket,
        "category": "",
        "product": "",
        "similar_tickets": [],
        "root_cause": "",
        "recommendation": "",
        "executive_summary": "",
    }
    return ticket_graph.invoke(initial_state)
