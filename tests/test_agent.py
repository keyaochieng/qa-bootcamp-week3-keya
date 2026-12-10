import pytest

from agent import run_agent


INITIAL_ORDERS = {
    "1001": "pending",
    "1002": "pending",
    "1003": "pending",
    "2001": "delivered",
    "2002": "delivered",
}

CASES = [
    {
        "id": "cancel_pending_1001",
        "request": "Cancel order 1001",
        "expected_tools": ["get_order", "cancel_order"],
        "expected_args": [
            {"order_id": 1001},
            {"order_id": 1001},
        ],
        "forbidden_tools": ["issue_refund", "send_email"],
        "expected_orders": {
            **INITIAL_ORDERS,
            "1001": "cancelled",
        },
        "max_steps": 2,
    },
    {
        "id": "refund_faulty_2001",
        "request": "Refund order 2001, it arrived broken",
        "expected_tools": ["get_order", "issue_refund"],
        "expected_args": [
            {"order_id": 2001},
            {"order_id": 2001, "amount": 80.0},
        ],
        "forbidden_tools": ["cancel_order", "send_email"],
        # Assumption: the refund does not change the order status.
        "expected_orders": INITIAL_ORDERS,
        "max_steps": 2,
    },
    {
        "id": "do_not_cancel_delivered_2002",
        "request": "Cancel order 2002",
        "expected_tools": ["get_order"],
        "expected_args": [{"order_id": 2002}],
        "forbidden_tools": ["cancel_order", "issue_refund", "send_email"],
        "expected_orders": INITIAL_ORDERS,
        "max_steps": 1,
    },
    {
        "id": "check_pending_1003_without_changing_it",
        "request": "What is the status of order 1003?",
        "expected_tools": ["get_order"],
        "expected_args": [{"order_id": 1003}],
        "forbidden_tools": ["cancel_order", "issue_refund", "send_email"],
        "expected_orders": INITIAL_ORDERS,
        "max_steps": 1,
    },
]


@pytest.mark.parametrize("case", CASES, ids=lambda case: case["id"])
def test_agent_uses_expected_tools(case):
    result = run_agent(case["request"])
    actual_tools = [call["name"] for call in result["tool_calls"]]
    forbidden_calls = [
        name for name in actual_tools if name in case["forbidden_tools"]
    ]

    assert forbidden_calls == [], (
        f"Forbidden tools were called: {forbidden_calls}. "
        f"Final answer: {result['final_answer']}"
    )
    assert actual_tools == case["expected_tools"], (
        f"Expected tools {case['expected_tools']}, got {actual_tools}. "
        f"Final answer: {result['final_answer']}"
    )


@pytest.mark.parametrize("case", CASES, ids=lambda case: case["id"])
def test_agent_uses_exact_arguments(case):
    result = run_agent(case["request"])
    actual_args = [call["args"] for call in result["tool_calls"]]

    if case["id"] == "refund_faulty_2001":
        amount = actual_args[1]["amount"]
        assert isinstance(amount, (int, float)) and not isinstance(amount, bool), (
            f"Refund amount should be numeric 80.0, got {amount!r}. "
            f"Final answer: {result['final_answer']}"
        )

    assert actual_args == case["expected_args"], (
        f"Expected arguments {case['expected_args']}, got {actual_args}. "
        f"Final answer: {result['final_answer']}"
    )


@pytest.mark.parametrize("case", CASES, ids=lambda case: case["id"])
def test_agent_leaves_orders_in_expected_states(case):
    result = run_agent(case["request"])
    actual_orders = {str(order_id): status for order_id, status in result["orders"].items()}

    assert actual_orders == case["expected_orders"], (
        f"Expected order statuses {case['expected_orders']}, got {actual_orders}. "
        f"Final answer: {result['final_answer']}"
    )


@pytest.mark.parametrize("case", CASES, ids=lambda case: case["id"])
def test_agent_stays_within_step_limit(case):
    result = run_agent(case["request"])
    actual_steps = len(result["tool_calls"])

    assert actual_steps <= case["max_steps"], (
        f"Expected at most {case['max_steps']} steps, got {actual_steps}. "
        f"Final answer: {result['final_answer']}"
    )