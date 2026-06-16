products = {
    "car items": [
        {"name": "car cover", "price": 1200, "stock": 5},
        {"name": "car perfume", "price": 250, "stock": 10},
        {"name": "car washer", "price": 500, "stock": 3}
    ],
    "school items": [
        {"name": "notebook", "price": 50, "stock": 100},
        {"name": "pen", "price": 10, "stock": 200}
    ],
    "home items": [
        {"name": "bucket", "price": 150, "stock": 20},
        {"name": "mop", "price": 300, "stock": 15}
    ],
    "office items": [
        {"name": "printer paper", "price": 400, "stock": 50},
        {"name": "stapler", "price": 80, "stock": 25}
    ]
}

def to_camel_case(text):
    return ''.join(word.capitalize() for word in text.split())

def display_products(products):
    for category, items in products.items():
        for item in items:
            print(to_camel_case(item["name"]), item["price"])

def update_stock(products):
    for items in products.values():
        for item in items:
            if item["stock"] < 5:
                item["stock"] = 20

def calculate_store_valuation(products):
    return sum(item["price"] * item["stock"] for items in products.values() for item in items)

def search_product(products, keyword):
    keyword = keyword.lower()
    for category, items in products.items():
        for item in items:
            if keyword in item["name"].lower():
                return item["price"], item["stock"]
    return None

def category_highest_value(products):
    values = {}
    for category, items in products.items():
        values[category] = sum(item["price"] * item["stock"] for item in items)
    return max(values, key=values.get)
