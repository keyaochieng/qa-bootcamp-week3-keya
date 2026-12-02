import requests


url = "https://api.practicesoftwaretesting.com/products"
response = requests.get(url, timeout=10)
products = response.json()

print("Status code:", response.status_code)
print("Total products:", products["total"])
