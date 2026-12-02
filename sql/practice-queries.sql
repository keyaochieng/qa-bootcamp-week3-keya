-- 1. List every product with its price.
SELECT name, price
FROM products;

-- 2. List products in the Power Tools category.
SELECT name, price
FROM products
WHERE category = 'Power Tools';

-- 3. Count all orders.
SELECT COUNT(*) AS order_count
FROM orders;

-- 4. Count orders by status.
SELECT status, COUNT(*) AS order_count
FROM orders
GROUP BY status;

-- 5. Find customers with more than three orders.
SELECT customer_id, COUNT(*) AS order_count
FROM orders
GROUP BY customer_id
HAVING COUNT(*) > 3;

-- 6. List customers alongside their orders, keeping customers with no orders.
SELECT c.name, o.id AS order_id
FROM customers AS c
LEFT JOIN orders AS o ON o.customer_id = c.id;

-- 7. Find customers who have never placed an order.
SELECT c.name
FROM customers AS c
LEFT JOIN orders AS o ON o.customer_id = c.id
WHERE o.id IS NULL;
