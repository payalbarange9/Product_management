import requests
from .models import Product


DUMMYJSON_URL = "https://dummyjson.com/products"


# Fetch products from external API
def fetch_products():

    try:
        response = requests.get(
            DUMMYJSON_URL,
            timeout=10
        )

        response.raise_for_status()

        data = response.json()

        return data["products"]

    except requests.exceptions.Timeout:
        raise Exception("API request timed out.")

    except requests.exceptions.ConnectionError:
        raise Exception("Internet connection failed.")

    except requests.exceptions.RequestException:
        raise Exception("Something went wrong with the API.")

def sync_products():

    products = fetch_products()

    created_count = 0
    updated_count = 0

    for item in products:

        product, created = Product.objects.update_or_create(
            external_id=item["id"],

            defaults={
                "title": item["title"],
                "description": item["description"],
                "category": item["category"],
                "price": item["price"],
                "stock": item["stock"],
                "brand": item.get("brand") or "",
            }
        )

        if created:
            created_count += 1
        else:
            updated_count += 1

    return {
        "created": created_count,
        "updated": updated_count,
        "total": len(products)
    }