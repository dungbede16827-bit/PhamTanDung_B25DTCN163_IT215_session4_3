from fastapi import FastAPI

app = FastAPI()

products = [
    {"id": 1, "name": "Laptop", "price": 15000000},
    {"id": 2, "name": "Mouse", "price": 200000},
    {"id": 3, "name": "Keyboard", "price": 500000},
    {"id": 4, "name": "Monitor", "price": 3000000}
]

@app.get("/products")
def get_products(keyword: str = None, max_price: float = None):

    if max_price is not None and max_price < 0:
        return {
            "detail": "Giá tối đa không được nhỏ hơn 0."
        }

    result = []

    for product in products:
        if keyword and keyword.lower() not in product["name"].lower():
            continue

        if max_price is not None and product["price"] > max_price:
            continue

        result.append(product)

    return {
        "data": result
    }