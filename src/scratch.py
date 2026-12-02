import requests
API = "https://api.practicesoftwaretesting.com"
cart = requests.post(f"{API}/carts", timeout=10).json()["id"]
pid = requests.get(f"{API}/products", timeout=10).json()["data"][0]["id"]
print("without quantity:", requests.post(f"{API}/carts/{cart}", json={"product_id": pid}, timeout=10).status_code)
print("with quantity:   ", requests.post(f"{API}/carts/{cart}", json={"product_id": pid, "quantity": 1}, timeout=10).status_code)
requests.delete(f"{API}/carts/{cart}", timeout=10)