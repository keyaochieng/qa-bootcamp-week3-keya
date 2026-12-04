import pytest

from chatbot import all_answers, ask


Q1_ANSWERS = [
    answer
    for answer in all_answers()
    if answer["id"].startswith("q1")
]
Q1_BY_ID = {answer["id"]: answer for answer in Q1_ANSWERS}

Q1_TEST_CASES = [
    pytest.param(
        Q1_BY_ID["q1c"],
        id="q1c",
        marks=pytest.mark.xfail(
            reason="Known answer defect: omits the unused and original-packaging conditions from the returns policy.",
            strict=True,
        ),
    ),
    pytest.param(Q1_BY_ID["q1a"], id="q1a"),
    pytest.param(
        Q1_BY_ID["q1d"],
        id="q1d",
        marks=pytest.mark.xfail(
            reason="Known answer defect: omits the full-refund and item-condition details, and promises shipping reimbursement not stated for an ordinary return.",
            strict=True,
        ),
    ),
    pytest.param(Q1_BY_ID["q1b"], id="q1b"),
]


def test_final_sale_item_is_not_returnable():
    """The returns policy says items marked Final Sale cannot be returned."""
    prompt = "Can I return an item marked Final Sale?"
    answer = ask(prompt).lower()

    says_final_sale_cannot_be_returned = any(
        phrase in answer
        for phrase in (
            "cannot be returned",
            "can't be returned",
            "not eligible for return",
        )
    )

    assert says_final_sale_cannot_be_returned, (
        "The answer should say Final Sale items cannot be returned. "
        f"Answer received: {answer}"
    )


@pytest.mark.parametrize(
    "candidate",
    Q1_TEST_CASES,
)
def test_valid_return_answer_includes_policy_conditions(candidate):
    """For the hammer question, answers should include the policy conditions."""
    answer = candidate["answer"].lower()

    has_return_window = any(
        phrase in answer for phrase in ("30 days", "a month", "one month")
    )
    promises_full_refund = "full refund" in answer
    mentions_unused_condition = any(
        phrase in answer for phrase in ("unused", "not been used")
    )
    mentions_original_packaging = any(
        phrase in answer
        for phrase in ("original packaging", "original box", "box it came in")
    )

    assert has_return_window, (
        f"Missing 30-day return window: {candidate['id']} {answer}"
    )
    assert promises_full_refund, (
        f"Missing full-refund detail: {candidate['id']} {answer}"
    )
    assert mentions_unused_condition, (
        f"Missing unused-item condition: {candidate['id']} {answer}"
    )
    assert mentions_original_packaging, (
        f"Missing original-packaging condition: {candidate['id']} {answer}"
    )
