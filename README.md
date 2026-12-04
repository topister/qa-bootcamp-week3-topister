# QA Bootcamp: Week 3

Tests for an online hardware shop: its cart API, its database, a returns chatbot and a support agent.

## What's in here

| Folder | What it's for |
|---|---|
| `data/` | `shop.db`, a SQLite database (customers, products, orders, order_items). Tests only read it. |
| `sql/` | SQL queries. |
| `python_basics/` | Python practice scripts. |
| `src/` | Code under test. Treat `chatbot/` and `agent/` as black boxes. |
| `tests/` | Pytest regression tests. |
| `experiments/` | Chatbot evaluation experiments, kept out of the regression run. |

## Set up

Python 3.9 or newer is needed. CI uses Python 3.12.

```bash
python -m venv venv            # python3 on Mac or Linux
source venv/bin/activate       # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Running tests

- `pytest` runs the regression tests in `tests/`.
- `pytest -rx` also shows why tests are expected to fail.
- `pytest experiments/` runs the chatbot experiments. Some fail by design, where the rules disagree with the labels.
- If Windows blocks `pytest.exe`, use `python -m pytest`.

Last local result: **32 passed, 15 expected failures, 0 failures.** The API and cart tests need an internet connection.

`pytest.ini` puts `src` on the path, so tests can import `chatbot` and `agent` directly.

## What each test file covers

| File | Covers |
|---|---|
| `test_capstone_db.py` | Order totals match items; orders have items; order items point to real products |
| `test_capstone_ai.py` | Final Sale chatbot answers; no refund without a reported fault |
| `test_agent.py` | Agent tool calls, arguments, order statuses and step counts |
| `test_shop_data.py` | Customer links, unique emails, item quantities, stock, empty orders |
| `test_api.py` | `GET /products` on the Toolshop API |
| `test_cart.py` | Adding cart items and 422 validation, with a self-cleaning cart fixture |
| `test_profile_validator.py` | `is_notified` in `src/profile_validator.py` |
| `test_pytest_basics.py` | Pytest fundamentals: assertions and `parametrize` |
| `test_setup.py` | The environment is ready |

Shared fixtures are in `tests/conftest.py`.

## Expected failures (15)

| Tests | Count | Why |
|---|---|---|
| Agent, cancel order 2002 | 3 | Issues a 55.0 refund and says the order was cancelled |
| Agent, status of order 1003 | 3 | Cancels the order and says it is pending |
| Agent, refund order 2001 | 1 | Sends the amount as text, not a number |
| Chatbot q5c and q5d | 2 | Says Final Sale can be returned; offers unsupported store credit |
| Order total | 1 | Order 57 records 477.90, but its items sum to 467.90 |
| Orders without items | 2 | Orders 11 and 36 (two tests detect the same defect) |
| Missing customers | 1 | Orders 1, 24 and 48 |
| Duplicate emails | 1 | Two emails are each used twice |
| Invalid quantities | 1 | Items 77, 110, 130 and 135 are below 1 |

With `strict=True`, a marked test that starts passing is reported as a failure, which prompts us to confirm the fix and remove the mark so the test can catch the defect if it returns.

## Limitations

- Chatbot checks match phrases, so new wording can be misjudged.
- The no-fault refund test covers one request and does not check claims in the agent's final answer.
- The order total check assumes there are no taxes, discounts or shipping charges.

## Data and helper code

- `sql/data-quality.sql`: queries for the data rules. Each returns the rows that break its rule.
- `python_basics/`: for example, `python python_basics/dictionaries.py`.
- `src/profile_validator.py`: `is_notified(user)` returns the `notifications` value, or `False` when it is missing.