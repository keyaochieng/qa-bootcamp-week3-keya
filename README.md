# QA Bootcamp: Week 3 starter

This is your starting point for Week 3. Create your own copy with **Use this template**, then clone your copy.

## What's in here

| Folder | What it's for |
|---|---|
| `data/` | `shop.db`, a SQLite database for an online hardware shop (customers, products, orders, order_items). |
| `sql/` | Your SQL queries go here. |
| `python_basics/` | Your Python practice scripts go here. |
| `src/` | Code you will test: `chatbot/` (a returns-policy chatbot) and `agent/` (a customer-support agent). Treat both as black boxes: test them through their functions and don't read their code. |
| `tests/` | Your pytest tests. `test_setup.py` checks your environment is ready. |

## Day 12 practice

- `sql/practice-queries.sql` contains seven read-only queries covering products, orders, and customer order history.
- `sql/data-quality.sql` contains read-only queries for the five shop-data rules and an optional order-total check.
- `python_basics/` contains short examples of dictionaries, functions, and conditionals.
- `src/profile_validator.py` safely reads notification settings when either `settings` or `notifications` is missing. Run it with `python3 src/profile_validator.py`.

## Day 13 pytest

Run the tests from the repository root with `pytest -v`. The test files cover:

- `tests/conftest.py`: shared `cart` (API setup and `DELETE /carts/{id}` cleanup in `finally`) and read-only `db` (`data/shop.db`) fixtures.
- `tests/test_pytest_basics.py`: simple assertions, parametrized tests, and pytest discovery.
- `tests/test_profile_validator.py`: parametrized checks for notification settings (including missing settings, missing/null values, notifications on, and notifications off).
- `tests/test_api.py`: Toolshop `GET /products` response status, positive `total`, and first-product `name` and `price`.
- `tests/test_cart.py`: adding a product and reading it back, plus rejecting a missing `quantity` using the `cart` fixture.
- `tests/test_shop_data.py`: database rules for valid order customers and unique customer emails, using the read-only SQLite fixture.

The two shop-data tests are expected to fail while `data/shop.db` contains the known orphan orders (3 rows) and duplicate email groups (2 groups). The missing-quantity API check currently receives `404` where the task expects `422`; this is recorded as an API behavior to investigate.

## You need

Python 3.9 or newer. Check with `python3 --version` (on Windows: `python --version`).

## Set up

Create a virtual environment in the project folder:

```bash
python3 -m venv venv
```

Activate it.

Mac or Linux:

```bash
source venv/bin/activate
```

Windows:

```
venv\Scripts\activate
```

Install the packages:

```bash
pip install -r requirements.txt
```

## Run the tests

```bash
pytest -v
```

You should see `13 passed, 3 failed` (the 3 failures are the expected shop-data rule violations and the `404` vs `422` cart API mismatch noted above). Because `pytest.ini` puts `src` on the path, your tests can import the code directly:

```python
from chatbot import ask, all_answers
from agent import run_agent
```