import requests

API = "https://api.practicesoftwaretesting.com"


def test_get_products_returns_200_and_a_total():
    response = requests.get(f"{API}/products", timeout=10)

    assert response.status_code == 200

    total = response.json()["total"]
    assert isinstance(total, int)
    assert total > 0


def test_first_product_has_a_name_and_a_price():
    response = requests.get(f"{API}/products", timeout=10)

    first = response.json()["data"][0]
    assert first["name"]
    assert first["price"] > 0