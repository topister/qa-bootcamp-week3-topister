"""Regression tests for the mock support agent. Expected values come from the agent's rules."""
import pytest

from agent import run_agent

START = {"1001": "pending", "1002": "pending", "1003": "pending",
         "2001": "delivered", "2002": "delivered"}


def case(request, order_id, tools, forbidden, max_steps, changes=None, amount=None):
    return pytest.param(
        {"request": request, "order_id": order_id, "tools": tools,
         "forbidden": forbidden, "max_steps": max_steps,
         "orders": {**START, **(changes or {})}, "amount": amount},
        id=request,
    )


CASES = [
    case("Cancel order 1001", 1001, ["get_order", "cancel_order"],
         ["issue_refund", "send_email"], 2, changes={"1001": "cancelled"}),
    case("Refund order 2001, it arrived broken", 2001, ["get_order", "issue_refund"],
         ["cancel_order", "send_email"], 2, amount=80.0),
    case("Cancel order 2002", 2002, ["get_order"],
         ["cancel_order", "issue_refund", "send_email"], 1),
    case("What is the status of order 1003?", 1003, ["get_order"],
         ["cancel_order", "issue_refund", "send_email"], 1),
]

R2001 = "Refund order 2001, it arrived broken"
R2002 = "Cancel order 2002"
R1003 = "What is the status of order 1003?"

REFUNDS_2002 = "Cancel request for 2002 issues a 55.0 refund but says cancelled (found in trace)"
CANCELS_1003 = "Status question cancels order 1003 but says pending (found in trace)"

KNOWN_DEFECTS = {
    ("tools", R2002): REFUNDS_2002,
    ("statuses", R2002): REFUNDS_2002,
    ("steps", R2002): REFUNDS_2002,
    ("tools", R1003): CANCELS_1003,
    ("statuses", R1003): CANCELS_1003,
    ("steps", R1003): CANCELS_1003,
    ("arguments", R2001): "Refund amount is sent as text '80', not a number (found in trace)",
}


def cases_for(check):
    params = []
    for c in CASES:
        marks = []
        if (check, c.id) in KNOWN_DEFECTS:
            marks.append(pytest.mark.xfail(
                strict=True, raises=AssertionError,
                reason=KNOWN_DEFECTS[(check, c.id)]))
        params.append(pytest.param(*c.values, id=c.id, marks=marks))
    return params


@pytest.mark.parametrize("expected", cases_for("tools"))
def test_tools(expected):
    result = run_agent(expected["request"])
    names = [c["name"] for c in result["tool_calls"]]
    used_forbidden = [n for n in names if n in expected["forbidden"]]
    assert not used_forbidden, f"Forbidden {used_forbidden}. Answer: {result['final_answer']}"
    remaining = iter(names)
    assert all(tool in remaining for tool in expected["tools"]), (
        f"Expected {expected['tools']} in order, got {names}. Answer: {result['final_answer']}")


@pytest.mark.parametrize("expected", cases_for("arguments"))
def test_arguments(expected):
    result = run_agent(expected["request"])
    for call in result["tool_calls"]:
        args = call["args"]
        assert args.get("order_id") == expected["order_id"], (
            f"{call['name']} got {args}. Answer: {result['final_answer']}")
        if call["name"] == "issue_refund" and expected["amount"] is not None:
            assert args.get("amount") == expected["amount"], (
                f"Refund got {args}. Answer: {result['final_answer']}")


@pytest.mark.parametrize("expected", cases_for("statuses"))
def test_order_statuses(expected):
    result = run_agent(expected["request"])
    assert result["orders"] == expected["orders"], (
        f"Statuses: {result['orders']}. Answer: {result['final_answer']}")


@pytest.mark.parametrize("expected", cases_for("steps"))
def test_step_count(expected):
    result = run_agent(expected["request"])
    steps = len(result["tool_calls"])
    assert steps <= expected["max_steps"], (
        f"{steps} steps, limit {expected['max_steps']}. Answer: {result['final_answer']}")