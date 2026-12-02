import requests
import sqlite3
from pathlib import Path
import pytest

API = "https://api.practicesoftwaretesting.com"


@pytest.fixture
def cart():
    # setup: create a cart
    r = requests.post(f"{API}/carts", timeout=10)
    assert r.status_code == 201, f"cart not created: {r.status_code} {r.text}"
    cart_id = r.json()["id"]

    yield cart_id  # hand the id to the test

    # cleanup: runs after the test, pass or fail
    requests.delete(f"{API}/carts/{cart_id}", timeout=10)


# @pytest.fixture
# def db():
#     conn = sqlite3.connect("data/shop.db")
#     yield conn
#     conn.close()

@pytest.fixture
def db():
    db_path = Path(__file__).resolve().parent.parent / "data" / "shop.db"
    conn = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
    yield conn
    conn.close()
