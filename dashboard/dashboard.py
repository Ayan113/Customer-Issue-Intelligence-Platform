import json
from pathlib import Path

import pandas as pd
import plotly.express as px
import requests
import streamlit as st


BASE_DIR = Path(__file__).resolve().parents[1]
DATA_PATH = BASE_DIR / "data" / "tickets.json"
API_URL = "http://localhost:8000/analyze-ticket"


@st.cache_data
def load_ticket_data() -> pd.DataFrame:
    with DATA_PATH.open("r", encoding="utf-8") as file:
        tickets = json.load(file)
    return pd.DataFrame(tickets)


def analyze_ticket(ticket: str) -> dict | None:
    try:
        response = requests.post(API_URL, json={"ticket": ticket}, timeout=60)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as error:
        st.error(f"API request failed: {error}")
        return None


def show_kpis(df: pd.DataFrame) -> None:
    total_tickets = len(df)
    total_categories = df["category"].nunique()
    total_products = df["product"].nunique()

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Tickets", total_tickets)
    col2.metric("Categories", total_categories)
    col3.metric("Products", total_products)


def show_charts(df: pd.DataFrame) -> None:
    col1, col2 = st.columns(2)
    issue_counts = df["category"].value_counts().reset_index()
    issue_counts.columns = ["category", "count"]
    product_counts = df["product"].value_counts().reset_index()
    product_counts.columns = ["product", "count"]

    col1.plotly_chart(
        px.bar(issue_counts, x="category", y="count", title="Issue Distribution"),
        use_container_width=True,
    )
    col2.plotly_chart(
        px.pie(product_counts, names="product", values="count", title="Product Distribution"),
        use_container_width=True,
    )

    trend_counts = df.groupby(["month", "category"]).size().reset_index(name="count")
    st.plotly_chart(
        px.line(trend_counts, x="month", y="count", color="category", title="Trending Issues"),
        use_container_width=True,
    )


def show_ticket_search(df: pd.DataFrame) -> None:
    search_text = st.text_input("Ticket Search", placeholder="Search historical support tickets")
    filtered = df
    if search_text:
        filtered = df[df["ticket"].str.contains(search_text, case=False, na=False)]
    st.dataframe(
        filtered[["id", "month", "product", "category", "ticket", "resolution"]].head(30),
        use_container_width=True,
        hide_index=True,
    )


def show_ai_viewer() -> None:
    st.subheader("AI Analysis Viewer")
    sample_ticket = st.text_area(
        "Customer Ticket",
        value="Battery drains quickly after firmware update on my wireless headphones.",
        height=100,
    )
    if st.button("Analyze Ticket", type="primary"):
        result = analyze_ticket(sample_ticket)
        if result:
            col1, col2 = st.columns(2)
            col1.info(f"Category: {result['category']}")
            col2.info(f"Product: {result['product']}")
            st.write("Root Cause")
            st.success(result["root_cause"])
            st.write("Recommendation")
            st.write(result["recommendation"])
            st.write("Similar Tickets")
            st.dataframe(pd.DataFrame(result["similar_tickets"]), use_container_width=True)


def show_executive_summary(df: pd.DataFrame) -> None:
    top_category = df["category"].value_counts().idxmax()
    top_product = df["product"].value_counts().idxmax()
    st.subheader("Executive Summary")
    st.write(
        f"The largest support volume is currently related to {top_category.lower()}, "
        f"with {top_product} appearing most frequently in historical tickets. "
        "The dashboard helps support leaders identify recurring issues, inspect similar cases, "
        "and use AI-generated guidance for faster triage."
    )


def main() -> None:
    st.set_page_config(page_title="Customer Issue Intelligence", layout="wide")
    st.title("Customer Issue Intelligence Platform")

    df = load_ticket_data()
    show_kpis(df)
    show_charts(df)
    show_ticket_search(df)
    show_ai_viewer()
    show_executive_summary(df)


if __name__ == "__main__":
    main()
