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
pytest
```

You should see `1 passed`. Because `pytest.ini` puts `src` on the path, your tests can import the code directly:

```python
from chatbot import ask, all_answers
from agent import run_agent
```

## Day 12: SQL and Python basics

- `sql/data-quality.sql`: SQL queries that check the shop database (`data/shop.db`) against
  business rules: orders with no customer, shared emails, order item quantity below 1,
  negative stock, orders with no items, and a stretch check that order totals match their items.
  Each query returns the rows that break its rule; no rows means the rule holds.
- `python_basics/`: one file per topic from the Python crash course (dictionaries, functions,
  conditionals). Run files with `python python_basics/conditionals.py`, `python python_basics/dictionaries.py`, `python python_basics/functions.py`.
- `src/profile_validator.py`: Python port of the TypeScript profile validator.
  `is_notified(user)` returns the `notifications` value, or `False` when `settings` or
  `notifications` is missing. Run it with `python src/profile_validator.py`.


## Day 13: pytest
#### Automated Tests

#### What Each Test File Covers

* tests/test_pytest_basics.py — Pytest fundamentals (assert statements and @pytest.mark.parametrize examples).
* tests/test_profile_validator.py — Parametrized unit tests for is_notified in src/profile_validator.py.
* tests/test_api.py — Automated GET /products checks against the Toolshop API.
* tests/test_cart.py — Cart API tests (adding items and 422 validation) using a self-cleaning cart fixture in tests/conftest.py.
* tests/test_shop_data.py — Read-only SQLite data quality checks against data/shop.db using the db fixture.

### Run the full test suite from the project root: 

pytest -v

## Running tests
- `pytest` runs the regression tests in `tests/`.
- `pytest experiments/` runs today's experiments.

If Windows blocks `pytest.exe`, use `python -m pytest` instead.