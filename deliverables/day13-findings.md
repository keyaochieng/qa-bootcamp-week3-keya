# Day 13 — pytest deliverables

## Plain-English validator cases

| Input | Expected result |
| --- | --- |
| Amina has notifications set to `true`. | `is_notified` returns `True`. |
| Brian has no `settings` key. | It returns `False`. |
| Chebet has `settings` but no `notifications` key. | It returns `False`. |
| My extra case: settings is present but set to `None`. | It handles the missing/invalid value and returns `False`. |
| Dina2 has notifications explicitly set to `false`. | It returns `False`. |

## Validator test runs

- The original four-case validator run passed: **4 passed**. I added the fifth notifications-off case after receiving feedback; I will record its result from a fresh run.
- I deliberately changed Brian's expected value to `True`. The `[settings-missing]` row failed at line 17 with `assert False is True`. This was a **test problem**: I had changed the expected value incorrectly. I restored it, and the original four-case parametrized version passed: **4 passed**.
- The pytest basics code-along passed: **4 passed** by itself. Together with the original four-case validator suite, that run showed **8 passed**.

## Toolshop products API

- The small request script printed status **200** and **Total products: 50**.
- `tests/test_api.py` checks for status 200, a numeric `total` greater than zero, and a non-empty name plus numeric price on the first product. Both tests passed: **2 passed**.
- Requests use `timeout=10`.

## Fixture sentence

The code after `yield` runs during fixture teardown, after the test finishes, and cleans up the resources the fixture set up—even if the test fails.

## Cart API results and cleanup proof

- The add-product test passed: it created a cart, added the first product, read the cart back and confirmed the product and quantity.
- The missing-quantity test expected **422**, as instructed, but the API returned **404** with `{"message":"Resource not found"}`. Product lookup and cart creation worked, and the request completed quickly. I kept the expected 422 assertion so the test exposes this mismatch. This is likely an **API/product behavior problem**, based on the requirement and the actual response; the assumption to confirm with the product owner is whether this case should return 422 or 404.
- To prove teardown runs on failure, I temporarily changed the add-product expected status from 200 to 201. The test failed because the API returned 200. The fixture still deleted cart `01m8v7dpekg9fbh1z79c3893qa`; a GET after the failed run returned **404**. I restored the expected status to 200.

## Database rule tests

Both tests are intentionally written to expect zero violating rows. They fail because the current database contains violations:

| Test | Actual rows | Classification and evidence |
| --- | ---: | --- |
| Every order belongs to an existing customer | 3 | **Data/product problem.** The query returned orders 1, 24 and 48 with customer IDs 9003, 9002 and 9001, which are absent from `customers`. |
| Customer emails are unique | 2 duplicate email groups | **Data/product problem.** The query returned two email groups with a count of 2: `faraji.bello@example.com` and `neema.achola@example.com`. |

These are not connection failures: pytest opened `data/shop.db` and ran the queries successfully. The `db` fixture opens it read-only and closes the connection after each test.

## Full run

My original `python -m pytest -q` run reported **12 passed, 3 failed**. The failures were the missing-quantity API result (404 instead of the required 422) and the two data rules above. Product API tests and cart creation/add/read-back passed, so the API was reachable during that run. I will attach a fresh full run after adding the fifth validator case.

## Screenshot checklist

- [ ] Pytest basics run showing at least one passing test.
- [ ] Validator deliberate-failure run, with the failed test, line, expected value and actual value visible.
- [ ] Validator passing run after restoring the expected value.
- [ ] Fresh five-case validator run: `./.venv/bin/python -m pytest -v tests/test_profile_validator.py`.
- [ ] Products request output showing status 200 and total 50.
- [ ] Passing products API tests.
- [ ] Cart add/read-back passing run.
- [ ] To reproduce the cleanup evidence, temporarily change the successful cart-add assertion from `200` to `201`, then run `./.venv/bin/python -m pytest -v -s tests/test_cart.py -k test_adding_a_product_works`. Capture the failure showing expected `201`, actual `200`, and the printed cart ID. Restore the assertion to `200`. Set `cart_id` to the ID printed by that run, then run `curl -i "https://api.practicesoftwaretesting.com/carts/$cart_id"`; capture the `404` response as a second screenshot.
- [ ] Full data-test run showing both failures, plus this page's classification table.
- [ ] Fresh full run: `./.venv/bin/python -m pytest -v -rx`; capture the complete summary and attach it here.

## Pull request

Add the Day 13 pull request link here after confirming which PR contains these changes: **[PR link pending]**.

## QA thinking line

Should a cart request without a quantity return a validation error (422) or a missing-resource error (404), and should the cart remain unchanged after the request is rejected?
