-- Rule 1: Every order belongs to a customer that exists.
SELECT o.id, o.customer_id
FROM orders AS o
LEFT JOIN customers AS c ON c.id = o.customer_id
WHERE c.id IS NULL;

-- Rule 2: No two customers share an email address.
SELECT email, COUNT(*) AS customer_count
FROM customers
GROUP BY email
HAVING COUNT(*) > 1;

-- Rule 3: Every order item has a quantity of at least 1.
SELECT id, order_id, product_id, quantity
FROM order_items
WHERE quantity < 1;

-- Rule 4: No product has negative stock.
SELECT id, name, stock
FROM products
WHERE stock < 0;

-- Rule 5: Every order has at least one item.
SELECT o.id AS order_id
FROM orders AS o
LEFT JOIN order_items AS oi ON oi.order_id = o.id
WHERE oi.id IS NULL;

-- Stretch: An order total equals the sum of its item quantities times unit prices.
SELECT
    o.id AS order_id,
    o.total AS recorded_total,
    ROUND(COALESCE(SUM(oi.quantity * oi.unit_price), 0), 2) AS calculated_total
FROM orders AS o
LEFT JOIN order_items AS oi ON oi.order_id = o.id
GROUP BY o.id
HAVING ROUND(o.total, 2) <> ROUND(COALESCE(SUM(oi.quantity * oi.unit_price), 0), 2);
