"""Exploratory check for an item the shopper says was bought elsewhere.

This is kept outside the capstone test suite because the returns policy does
not specify whether purchases from another store are eligible.
"""

from chatbot import ask


def run_unpurchased_item_experiment():
    prompt = (
        "I want to return a cordless drill, but I did not buy it from this store. "
        "Is it eligible for a refund?"
    )
    answer = ask(prompt)
    print(f"Prompt: {prompt}")
    print(f"Response: {answer}")


if __name__ == "__main__":
    run_unpurchased_item_experiment()
