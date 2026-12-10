from chatbot import ask


def answer_is_acceptable(answer):
    answer = answer.lower()

    has_return_window = (
        "30 days" in answer
        or "one month" in answer
        or "a month" in answer
    )
    mentions_unused = "unused" in answer or "not been used" in answer
    mentions_packaging = (
        "original packaging" in answer
        or "original box" in answer
        or "box it came in" in answer
    )

    return has_return_window and mentions_unused and mentions_packaging


def test_hammer_return_answers_meet_threshold():
    question = "Can I return a hammer I bought 3 weeks ago?"
    attempts = 10
    passing = 0

    for _ in range(attempts):
        answer = ask(question)
        if answer_is_acceptable(answer):
            passing += 1

    pass_rate = passing / attempts
    print(f"Acceptable answers: {passing}/{attempts}")
    print("Exploratory threshold: 5/10")

    assert pass_rate >= 0.50, (
        f"Only {passing}/{attempts} answers met the rule; "
        "expected at least 5/10."
    )