"""Capstone: data integrity rules for data/shop.db."""
import sqlite3
from pathlib import Path

import pytest

DB_PATH = Path(__file__).resolve().parents[1] / "data" / "shop.db"


@pytest.fixture
def shop_db():
    connection = sqlite3.connect(f"{DB_PATH.as_uri()}?mode=ro", uri=True)
    # Guard: with no orders, both rules would pass without checking anything
    assert connection.execute("SELECT COUNT(*) FROM orders").fetchone()[0] > 0
    yield connection
    connection.close()

@pytest.mark.xfail(strict=True, raises=AssertionError,
    reason="Order 57 total is 477.90 but its items sum to 467.90 (found by query)")
def test_order_total_matches_items(shop_db):
    """Rule 1: the order total equals the sum of quantity x unit_price."""
    mismatches = shop_db.execute("""
        SELECT o.id, o.total,
               ROUND(COALESCE(SUM(i.quantity * i.unit_price), 0), 2) AS items_total
        FROM orders o
        LEFT JOIN order_items i ON i.order_id = o.id
        GROUP BY o.id, o.total
        HAVING ROUND(o.total * 100)
               <> ROUND(COALESCE(SUM(i.quantity * i.unit_price), 0) * 100)
    """).fetchall()
    assert mismatches == [], f"(order id, total, items total): {mismatches}"

@pytest.mark.xfail(strict=True, raises=AssertionError,
    reason="Orders 11 and 36 have no items (found by LEFT JOIN query)")
def test_every_order_has_an_item(shop_db):
    """Rule 2: every order, including a pending one, has at least one item."""
    empty = shop_db.execute("""
        SELECT o.id, o.status, o.total
        FROM orders o
        LEFT JOIN order_items i ON i.order_id = o.id
        WHERE i.id IS NULL
    """).fetchall()
    assert empty == [], f"(order id, status, total) with no items: {empty}"

def test_every_order_item_has_an_existing_product(shop_db):
    """Rule 3: the shop can only sell a product it has on record."""
    unknown = shop_db.execute("""
        SELECT i.id, i.order_id, i.product_id
        FROM order_items i
        LEFT JOIN products p ON p.id = i.product_id
        WHERE p.id IS NULL
    """).fetchall()
    assert unknown == [], f"(item id, order id, product id): {unknown}"