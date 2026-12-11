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
| `experiments/` | Exploratory checks that are not part of the capstone test suite. |

## Day 12 practice

- `sql/practice-queries.sql` contains seven read-only queries covering products, orders, and customer order history.
- `sql/data-quality.sql` contains read-only queries for the five shop-data rules and an optional order-total check.
- `python_basics/` contains short examples of dictionaries, functions, and conditionals.
- `src/profile_validator.py` safely reads notification settings when either `settings` or `notifications` is missing. Run it with `python3 src/profile_validator.py`.

## Running the test suite

Activate the virtual environment, then run the full suite from the repository root (`pytest -v` or `python -m pytest -rx`):

```bash
python -m pytest -rx
```

The `-rx` option prints the reasons for tests marked as expected failures.

### Test-file coverage

- `tests/conftest.py`: shared `cart` (API setup and `DELETE /carts/{id}` cleanup in `finally`) and read-only `db` (`data/shop.db`) fixtures.
- `tests/test_pytest_basics.py`: basic assertions and parametrized tests.
- `tests/test_profile_validator.py`: parametrized notification behavior when profile settings are present, missing, `None`, or explicitly `False` (`notifications-off`).
- `tests/test_api.py`: Toolshop `GET /products` response status, positive `total`, and first-product `name` and `price`.
- `tests/test_cart.py`: adding a product and reading it back, plus rejecting a missing `quantity` using the `cart` fixture.
- `tests/test_shop_data.py`: read-only checks for valid order customers and unique customer emails.
- `tests/test_capstone_ai.py`: returns chatbot behavior for Final Sale items and the policy conditions in the stored hammer-return answers.
- `tests/test_capstone_db.py`: four read-only data-integrity rules for order totals, order customers, and customer emails.
- `tests/test_setup.py`: confirms the Python environment meets the minimum version.
- `experiments/unpurchased_item_experiment.py`: exploratory prompt about returning an item bought elsewhere; it is outside pytest's `tests/` discovery path because the policy does not define the expected result.

### Expected failures

Known defects are marked with `pytest.mark.xfail(..., strict=True)` so they remain visible without appearing as unexpected failures:

- `tests/test_capstone_ai.py` cases `q1c` and `q1d`: saved answers omit required return-policy details.
- `tests/test_capstone_db.py::test_orders_have_positive_total`: orders 11 and 36 have zero totals.
- `tests/test_capstone_db.py::test_order_totals_match_line_items`: order 57's total is 10.00 higher than its item rows under the rule being checked.
- `tests/test_capstone_db.py::test_every_order_belongs_to_existing_customer` and `tests/test_shop_data.py::test_every_order_has_a_customer`: orders 1, 24, and 48 reference missing customers `(9003, 9002, 9001)`.
- `tests/test_capstone_db.py::test_customer_emails_are_unique` and `tests/test_shop_data.py::test_customer_emails_are_unique`: 2 duplicate customer email groups (`faraji.bello@example.com`, `neema.achola@example.com`) were found.
- `tests/test_cart.py::test_missing_quantity_is_rejected`: a valid cart was confirmed, but a request without `quantity` returned 404 instead of the expected 422.

With `strict=True`, pytest treats a marked test that unexpectedly passes as a failure (XPASS). This is useful because it alerts us to check whether the known defect has been fixed and whether the xfail marker should be removed.

### Continuous integration

`.github/workflows/tests.yml` runs pytest on GitHub Actions after each push, using Python 3.12. The first Day 15 CI run timed out while connecting to the external Toolshop API; the local run passed those API tests. This was diagnosed as an environment/network issue, not a confirmed product defect.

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

## Importing application code in tests

Because `pytest.ini` puts `src` on the Python path, tests can import the code directly:

```python
from chatbot import ask, all_answers
from agent import run_agent
```