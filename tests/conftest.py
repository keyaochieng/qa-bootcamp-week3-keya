from pathlib import Path
import sqlite3

import pytest
import requests


API_URL = "https://api.practicesoftwaretesting.com"
DB_PATH = Path(__file__).resolve().parent.parent / "data" / "shop.db"


@pytest.fixture
def cart():
    response = requests.post(f"{API_URL}/carts", timeout=10)
    assert response.status_code in (200, 201)
    cart_id = response.json()["id"]

    try:
        yield cart_id
    finally:
        requests.delete(f"{API_URL}/carts/{cart_id}", timeout=10)


@pytest.fixture
def db():
    connection = sqlite3.connect(f"file:{DB_PATH}?mode=ro", uri=True)
    try:
        yield connection
    finally:
        connection.close()
