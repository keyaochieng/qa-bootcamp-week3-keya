import pytest


@pytest.mark.xfail(
    reason="Known data defect: the query found orders 1, 24, and 48 referencing missing customers 9003, 9002, and 9001.",
    strict=True,
)
def test_every_order_has_a_customer(db):
    rows = db.execute(
        """
        SELECT o.id, o.customer_id
        FROM orders AS o
        LEFT JOIN customers AS c ON c.id = o.customer_id
        WHERE c.id IS NULL
        """
    ).fetchall()

    assert rows == [], f"Found {len(rows)} violating rows: {rows}"



@pytest.mark.xfail(
    reason="Known data defect: the query found duplicate emails faraji.bello@example.com and neema.achola@example.com.",
    strict=True,
)
def test_customer_emails_are_unique(db):
    rows = db.execute(
        """
        SELECT email, COUNT(*) AS customer_count
        FROM customers
        GROUP BY email
        HAVING COUNT(*) > 1
        """
    ).fetchall()

    assert rows == [], f"Found {len(rows)} violating rows: {rows}"

