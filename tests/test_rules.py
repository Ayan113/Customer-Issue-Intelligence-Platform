from llm.model import categorize_with_rules, generate_insights_with_rules


def test_battery_ticket_is_categorized() -> None:
    result = categorize_with_rules("Battery drains quickly after firmware update")

    assert result["category"] == "Battery Issues"


def test_display_ticket_product_is_smart_tv() -> None:
    result = categorize_with_rules("TV screen flickers when using HDMI")

    assert result["product"] == "Smart TV"


def test_rule_based_insights_return_expected_keys() -> None:
    result = generate_insights_with_rules(
        ticket="Bluetooth headphones keep disconnecting",
        category="Connectivity Issues",
        product="Headphones",
        similar_tickets=[],
    )

    assert "root_cause" in result
    assert "recommendation" in result
    assert "executive_summary" in result


def test_rule_based_insights_include_retrieval_context() -> None:
    result = generate_insights_with_rules(
        ticket="TV screen flickers after firmware update",
        category="Display Problems",
        product="Smart TV",
        similar_tickets=[
            {
                "product": "Smart TV",
                "category": "Display Problems",
                "similarity_score": 0.82,
            }
        ],
    )

    assert "Retrieval evidence" in result["root_cause"]
    assert "Business signal" in result["executive_summary"]
