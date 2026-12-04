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
