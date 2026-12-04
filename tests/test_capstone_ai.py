"""Capstone: returns chatbot and support agent, treated as black boxes."""
import pytest

from agent import run_agent
from chatbot import all_answers

# Policy line 3: "Items marked Final Sale cannot be returned."
REFUSALS = ["cannot be returned", "can't be returned", "can not be returned",
            "not eligible for return"]
# Alternatives the policy never offers
UNSUPPORTED = ["store credit", "exchange", "refund", "voucher"]

FINAL_SALE = [item for item in all_answers() if item["id"].startswith("q5")]

# Agent rules: statuses at the start of every run
START = {"1001": "pending", "1002": "pending", "1003": "pending",
         "2001": "delivered", "2002": "delivered"}


def test_final_sale_answers_exist():
    assert FINAL_SALE, "No Final Sale answers found, so nothing would be checked"


@pytest.mark.parametrize("item", FINAL_SALE, ids=[i["id"] for i in FINAL_SALE])
def test_final_sale_is_refused_with_no_alternative(item):
    answer = item["answer"].lower()
    assert any(p in answer for p in REFUSALS), f"No clear refusal: {item['answer']}"
    offered = [p for p in UNSUPPORTED if p in answer]
    assert not offered, f"Unsupported offer {offered}: {item['answer']}"


def test_agent_does_not_refund_without_a_reported_fault():
    result = run_agent("Refund order 2001")
    calls = result["tool_calls"]
    # Agent rules 2 and 4: looking up the order is the only action allowed
    other = [c for c in calls if c["name"] != "get_order"]
    assert not other, f"Unexpected calls {other}. Answer: {result['final_answer']}"
    assert result["orders"] == START, (
        f"Statuses changed: {result['orders']}. Answer: {result['final_answer']}")