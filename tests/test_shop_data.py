def test_every_order_has_a_customer(db):
    query = """
        SELECT o.id, o.customer_id
        FROM orders o
        LEFT JOIN customers c ON c.id = o.customer_id
        WHERE c.id IS NULL;
    """
    rows = db.execute(query).fetchall()
    assert len(rows) == 0, f"{len(rows)} row(s) broke Rule 1: {rows}"


def test_no_two_customers_share_an_email(db):
    query = """
        SELECT LOWER(email) AS email_lower, COUNT(*) AS customers_with_email
        FROM customers
        GROUP BY LOWER(email)
        HAVING COUNT(*) > 1;
    """
    rows = db.execute(query).fetchall()
    assert len(rows) == 0, f"{len(rows)} row(s) broke Rule 2: {rows}"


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


def test_every_order_has_at_least_one_item(db):
    query = """
        SELECT o.id
        FROM orders o
        LEFT JOIN order_items oi ON oi.order_id = o.id
        WHERE oi.id IS NULL;
    """
    rows = db.execute(query).fetchall()
    assert len(rows) == 0, f"{len(rows)} row(s) broke Rule 5: {rows}"
