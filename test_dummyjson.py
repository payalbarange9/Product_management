
import requests

url = "https://dummyjson.com/products"

response = requests.get(url)

print("Status Code:", response.status_code)

data = response.json()

products = data["products"]

for product in products:

    print("ID:", product["id"])
    print("Title:", product["title"])
    print("Description:", product["description"])
    print("Category:", product["category"])
    print("Price:", product["price"])
    print("Stock:", product["stock"])
    print("Brand:", product.get("brand"))

    print("----------------------")

