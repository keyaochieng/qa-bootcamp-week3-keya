import pytest
import sqlite3


@pytest.mark.xfail(
    reason="Known data defect: the positive-total query found orders 11 and 36 with total 0.0.",
    strict=True,
)
def test_orders_have_positive_total(db):
    """My integrity rule: every order must have a total greater than zero."""
    rows = db.execute(
        """
        SELECT id, total
        FROM orders
        WHERE total IS NULL OR total <= 0
        """
    ).fetchall()

    assert rows == [], f"Orders with a missing, zero, or negative total: {rows}"


@pytest.mark.xfail(
    reason="Known data discrepancy under this rule: order 57 is cancelled and totals 477.90, while its item rows sum to 467.90; the orders table has no shipping or tax fields.",
    strict=True,
)
def test_order_totals_match_line_items(db):
    """My rule: order total equals the sum of quantity times unit price."""
    rows = db.execute(
        """
        SELECT
            o.id,
            o.total,
            COALESCE(SUM(oi.quantity * oi.unit_price), 0) AS calculated_total
        FROM orders AS o
        LEFT JOIN order_items AS oi ON oi.order_id = o.id
        GROUP BY o.id, o.total
        HAVING o.total IS NULL
            OR ABS(o.total - COALESCE(SUM(oi.quantity * oi.unit_price), 0)) > 0.01
        """
    ).fetchall()

    # Assumption: differences of one cent or less are acceptable rounding variance.
    assert rows == [], (
        "Orders whose recorded total differs from their line-item total "
        f"(order_id, recorded_total, calculated_total): {rows}"
    )


@pytest.mark.xfail(
    reason="Known data defect: the query found orders 1, 24, and 48 referencing missing customers 9003, 9002, and 9001.",
    strict=True,
)
def test_every_order_belongs_to_existing_customer(db):
    """My rule: every order's customer_id must match a customer id."""
    rows = db.execute(
        """
        SELECT o.id, o.customer_id
        FROM orders AS o
        LEFT JOIN customers AS c ON c.id = o.customer_id
        WHERE c.id IS NULL
        """
    ).fetchall()

    assert rows == [], f"Orders pointing to missing customers: {rows}"


@pytest.mark.xfail(
    reason="Known data defect: the query found duplicate emails faraji.bello@example.com and neema.achola@example.com.",
    strict=True,
)
def test_customer_emails_are_unique(db):
    """My rule: customer email addresses are unique, ignoring case and outer spaces."""
    rows = db.execute(
        """
        SELECT LOWER(TRIM(email)) AS normalized_email, COUNT(*) AS duplicate_count
        FROM customers
        WHERE email IS NOT NULL
        GROUP BY LOWER(TRIM(email))
        HAVING COUNT(*) > 1
        """
    ).fetchall()

    assert rows == [], f"Duplicate customer email addresses: {rows}"

def test_positive_total_rule_detects_a_planted_bad_row():
    demo_db = sqlite3.connect(":memory:")
    try:
        demo_db.execute(
            "CREATE TABLE orders (id INTEGER PRIMARY KEY, total REAL)"
        )
        demo_db.executemany(
            "INSERT INTO orders (id, total) VALUES (?, ?)",
            [(1, 25.0), (2, 0.0)],
        )

        bad_orders = demo_db.execute(
            """
            SELECT id, total
            FROM orders
            WHERE total IS NULL OR total <= 0
            """
        ).fetchall()
    finally:
        demo_db.close()

    assert bad_orders == [(2, 0.0)]
