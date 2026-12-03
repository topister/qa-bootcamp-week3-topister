import requests

response = requests.get("https://api.practicesoftwaretesting.com/products", timeout=10)
print("status code:", response.status_code)
print("total products:", response.json()["total"])