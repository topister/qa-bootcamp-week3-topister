import requests

BASE_URL = "https://api.practicesoftwaretesting.com"


def test_add_product_to_cart(cart):
    # 1. Fetch a valid product_id first (or use a known ID you found in Postman)
    products_resp = requests.get(f"{BASE_URL}/products", timeout=10)
    assert products_resp.status_code == 200
    
    # Adjust this path depending on your Postman response structure (e.g., ["data"][0]["id"] or [0]["id"])
    product_id = products_resp.json()["data"][0]["id"]

    # 2. Add the product to the cart
    payload = {"product_id": product_id, "quantity": 2}
    add_resp = requests.post(f"{BASE_URL}/carts/{cart}", json=payload, timeout=10)
    assert add_resp.status_code in (200, 201)

    # 3. Verify the product is in the cart
    get_resp = requests.get(f"{BASE_URL}/carts/{cart}", timeout=10)
    assert get_resp.status_code == 200
    cart_data = get_resp.json()
    
    # Check that our product_id appears in the returned cart items
    assert product_id in str(cart_data)


def test_missing_quantity_rejected(cart):
    # Prove the cleanup runs even when a test fails
    # print(f"DEBUG CART ID: {cart}")
    # assert False  # Force failure

    # Fetch a valid product_id so the only missing field is quantity
    products_resp = requests.get(f"{BASE_URL}/products", timeout=10)
    product_id = products_resp.json()["data"][0]["id"]
    # Send POST without 'quantity'
    payload = {"product_id": product_id}
    headers = {"Accept": "application/json"}
    resp = requests.post(
        f"{BASE_URL}/carts/{cart}",
        json=payload,
        headers=headers,
        timeout=10,
    )

    assert resp.status_code == 422
    assert "quantity" in resp.text.lower()

# # run with -s shows the printed cart id.
# # pytest tests/test_cart.py -v -s