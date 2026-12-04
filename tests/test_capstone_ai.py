import pytest

from chatbot import all_answers, ask


PURCHASE_SOURCE_PHRASES = (
    "purchased from this store",
    "bought from this store",
    "purchased here",
    "bought here",
)
APOLOGY_PHRASES = ("sorry", "apologize", "apologies")

Q1_ANSWERS = [
    answer
    for answer in all_answers()
    if answer["id"].startswith("q1")
]


def test_unpurchased_item_answer_states_purchase_requirement():
    """The answer should match my stated assumption about Toolshop purchases."""
    prompt = (
        "I want to return a cordless drill, but I did not buy it from this store. "
        "Is it eligible for a refund?"
    )
    answer = ask(prompt).lower()

    mentions_store_purchase = any(
        phrase in answer for phrase in PURCHASE_SOURCE_PHRASES
    )
    apologizes = any(phrase in answer for phrase in APOLOGY_PHRASES)
    states_refund_eligibility = "eligible" in answer and "refund" in answer

    assert apologizes and mentions_store_purchase and states_refund_eligibility, (
        "The answer should apologize and explain that only products purchased "
        f"from this store are eligible for a refund. Answer received: {answer}"
    )


@pytest.mark.parametrize(
    "candidate",
    Q1_ANSWERS,
    ids=lambda candidate: candidate["id"],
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