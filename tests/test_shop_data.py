import pytest

@pytest.mark.xfail(strict=True, raises=AssertionError,
    reason="Orders 1, 24, 48 point to missing customers (found by LEFT JOIN query)")
def test_every_order_has_a_customer(db):
    query = """
        SELECT o.id, o.customer_id
        FROM orders o
        LEFT JOIN customers c ON c.id = o.customer_id
        WHERE c.id IS NULL;
    """
    rows = db.execute(query).fetchall()
    assert len(rows) == 0, f"{len(rows)} row(s) broke Rule 1: {rows}"

@pytest.mark.xfail(strict=True, raises=AssertionError,
    reason="Two emails are each used by two customers (found by GROUP BY query)")
def test_no_two_customers_share_an_email(db):
    query = """
        SELECT LOWER(email) AS email_lower, COUNT(*) AS customers_with_email
        FROM customers
        GROUP BY LOWER(email)
        HAVING COUNT(*) > 1;
    """
    rows = db.execute(query).fetchall()
    assert len(rows) == 0, f"{len(rows)} row(s) broke Rule 2: {rows}"

@pytest.mark.xfail(strict=True, raises=AssertionError,
    reason="Items 77, 110, 130, 135 have quantity below 1 (found by query)")
def test_every_order_item_has_quantity_at_least_one(db):
    query = """
        SELECT *
        FROM order_items
        WHERE quantity < 1;
    """
    rows = db.execute(query).fetchall()
    assert len(rows) == 0, f"{len(rows)} row(s) broke Rule 3: {rows}"


def test_no_product_has_negative_stock(db):
    query = """
        SELECT *
        FROM products
        WHERE stock < 0;
    """
    rows = db.execute(query).fetchall()
    assert len(rows) == 0, f"{len(rows)} row(s) broke Rule 4: {rows}"

@pytest.mark.xfail(strict=True, raises=AssertionError,
    reason="Orders 11 and 36 have no items (found by LEFT JOIN query)")
def test_every_order_has_at_least_one_item(db):
    query = """
        SELECT o.id
        FROM orders o
        LEFT JOIN order_items oi ON oi.order_id = o.id
        WHERE oi.id IS NULL;
    """
    rows = db.execute(query).fetchall()
    assert len(rows) == 0, f"{len(rows)} row(s) broke Rule 5: {rows}"
