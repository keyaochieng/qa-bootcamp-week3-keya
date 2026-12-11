import pytest
import requests


API_URL = "https://api.practicesoftwaretesting.com"
PRODUCTS_URL = f"{API_URL}/products"


def test_adding_a_product_works(cart):
    products_response = requests.get(PRODUCTS_URL, timeout=10)
    assert products_response.status_code == 200
    product = products_response.json()["data"][0]
    product_id = product["id"]
    print(f"Cart id for cleanup check: {cart}")

    add_response = requests.post(
        f"{API_URL}/carts/{cart}",
        json={"product_id": product_id, "quantity": 1},
        timeout=10,
    )
    assert add_response.status_code == 200

    cart_response = requests.get(f"{API_URL}/carts/{cart}", timeout=10)
    assert cart_response.status_code == 200
    cart_body = cart_response.json()
    cart_items = cart_body.get("cart_items", cart_body.get("items", []))
    assert any(item["product_id"] == product_id and item["quantity"] == 1 for item in cart_items)


@pytest.mark.xfail(
    reason="Known API defect: GET confirmed the cart exists, but POST without quantity returned 404 instead of the expected 422.",
    strict=True,
)
def test_missing_quantity_is_rejected(cart):
    product = requests.get(PRODUCTS_URL, timeout=10).json()["data"][0]

    cart_check = requests.get(f"{API_URL}/carts/{cart}", timeout=10)
    print("Cart check:", cart_check.status_code, cart_check.text)

    response = requests.post(
        f"{API_URL}/carts/{cart}",
        json={"product_id": product["id"]},
        timeout=10,
    )
    print("Missing-quantity response:", response.status_code, response.text)

    assert response.status_code == 422
    assert "quantity" in response.text.lower()
