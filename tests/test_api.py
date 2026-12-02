import requests


PRODUCTS_URL = "https://api.practicesoftwaretesting.com/products"


def test_products_returns_success_and_a_positive_total():
    response = requests.get(PRODUCTS_URL, timeout=10)

    assert response.status_code == 200
    products = response.json()
    assert isinstance(products["total"], int)
    assert products["total"] > 0


def test_first_product_has_name_and_price():
    response = requests.get(PRODUCTS_URL, timeout=10)
    products = response.json()

    assert response.status_code == 200
    assert products["data"]
    first_product = products["data"][0]
    assert first_product["name"]
    assert isinstance(first_product["price"], (int, float))
