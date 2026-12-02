# Day 12 — SQL and Python deliverables

## SQL practice query results

| Query | Result observed | Deduction |
| --- | --- | --- |
| `SELECT name, price FROM products;` | 24 rows | The query returns all product names and prices. |
| `SELECT name, price FROM products WHERE category = 'Power Tools';` | 6 rows | Six products are in the Power Tools category. |
| `SELECT COUNT(*) FROM orders;` | 60 | The database contains 60 orders. |
| `SELECT status, COUNT(*) FROM orders GROUP BY status;` | 4 rows: cancelled 13, delivered 13, pending 18, shipped 16 | Orders are grouped into four statuses; the counts sum to 60. |
| `SELECT customer_id, COUNT(*) FROM orders GROUP BY customer_id HAVING COUNT(*) > 3;` | 4 rows: customer 7 has 5 orders; customers 20, 29 and 30 have 4 each | Four customers have more than three orders. |
| `SELECT c.name, o.id FROM customers c LEFT JOIN orders o ON o.customer_id = c.id;` | 63 rows | Customers without orders remain in the results with an empty order id. |
| `SELECT c.name FROM customers c LEFT JOIN orders o ON o.customer_id = c.id WHERE o.id IS NULL;` | 6 rows | Six customers have never placed an order. |

## Data quality checks

1. **Orders must reference an existing customer — broken, 3 rows.** Orders 1, 24 and 48 reference customer IDs 9003, 9002 and 9001, which are not present in `customers`.
2. **Customer emails must be unique — broken, 2 duplicate email groups.** `faraji.bello@example.com` and `neema.achola@example.com` each appear twice (four customer records in total).
3. **Order item quantity must be at least 1 — broken, 4 rows.** The violating quantities are 0, -2, -1 and 0.
4. **Product stock must not be negative — holds, 0 rows.** To check that the query can find matching rows, I changed the condition to `stock > 100`; that returned 3 rows.
5. **Every order must have at least one item — broken, 2 rows.** Orders 11 and 36 have no matching order item.

**Stretch check:** Order 57's recorded total is 477.90, while its items sum to 467.90, a difference of 10.00.

## Bug report

**Title:** Orders are linked to customer IDs that do not exist

**Steps to reproduce:** Run the first query in `sql/data-quality.sql`, which left-joins `orders` to `customers` and returns orders whose customer ID has no matching customer.

**Expected:** Every order is linked to an existing customer, so the query returns no rows.

**Actual:** It returns orders 1, 24 and 48 with customer IDs 9003, 9002 and 9001, which are absent from the customer table.

**Impact and priority:** Customer support and reporting may be unable to identify the customer for these orders. I ranked this first because it affects the integrity of order ownership, a key link used to retrieve customer order history.

## What a screen-only tester might miss

The order could still appear on screen with a status, date and total, so a basic checkout or order-list check might pass. The broken customer relationship may only become visible when staff open the customer history or run a report that joins orders to customers.

## QA thinking line

Could I confirm that every order still points to a real customer in the database, even when the order looks normal on the screen?

## TypeScript-to-Python note

The TypeScript `Profile` type becomes a Python dictionary with the same keys. The three example users keep the same cases: notifications set to true, no `settings`, and `settings` present without `notifications`. Python's `dict.get()` safely returns `None` for a missing settings key and a default of `False` for a missing notifications key, so `is_notified` returns false without raising an error.

## Screenshot checklist

- Add one DBeaver screenshot for each of the seven practice queries, showing the SQL and result.
- Add one DBeaver screenshot for each of the five data-quality queries, with the matching deduction above.
- Add a screenshot showing `src/profile_validator.py` output for all three users.
- Add screenshots showing the code and terminal output for two Python basics topics.
