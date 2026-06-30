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
    if max_price < 0:
        return {
            "detail": "max_price không được âm"
        }

    lst = products

    if keyword:
        lst = []

        for product in products:
            if keyword.lower() in product["name"].lower():
                list.append(product)

    if max_price is not None:
        lst_2 = []

        for product in lst:
            if product["price"] <= max_price:
                lst_2.append(product)

        lst = lst_2

    return lst