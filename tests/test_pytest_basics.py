"""Small examples for practising pytest assertions."""


def add_numbers(first, second):
    return first + second


def test_add_numbers_returns_the_sum():
    assert add_numbers(2, 3) == 5


def test_text_contains_expected_word():
    message = "Pytest makes checks repeatable"
    assert "repeatable" in message


def test_value_is_not_empty():
    products = ["Combination Pliers"]
    assert products


def test_add_numbers_with_several_inputs():
    import pytest

    cases = [(1, 2, 3), (5, 5, 10), (-1, 1, 0)]
    for first, second, expected in cases:
        assert add_numbers(first, second) == expected
