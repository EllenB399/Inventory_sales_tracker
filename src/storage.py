#storage.py
#Store product and sales information

import json
import os

from models import Product


# Store the location of the data folder
DATA_FOLDER = "data"

# Store the names of the JSON files
PRODUCTS_FILE = os.path.join(DATA_FOLDER, "products.json")
SALES_FILE = os.path.join(DATA_FOLDER, "sales.json")

# Store sample product information using Product objects
products = {
    "DRK001": Product(
        "DRK001", "Latte", "Drink", 3.00, 2, 3, True
    ),
    "DRK002": Product(
        "DRK002", "Drip Coffee", "Drink", 2.00, 20, 5, True
    ),
    "FD001": Product(
        "FD001", "Blueberry Scone", "Food", 3.00, 8, 2, True
    ),
    "FD002": Product(
        "FD002", "Cranberry Scone", "Food", 3.00, 4, 2, True
    ),
    "FD003": Product(
        "FD003", "Bagel", "Food", 3.50, 12, 3, True
    )
}

# Store sample sales transactions in a list of dictionaries
sales_history = [
    {
        "transaction_id": "TXN1",
        "sku": "DRK001",
        "product_name": "Latte",
        "unit_price": 3.00,
        "quantity_sold": 1,
        "subtotal": 3.00,
        "date": "2026-12-01 09:00:00"
    },
    {
        "transaction_id": "TXN2",
        "sku": "FD001",
        "product_name": "Blueberry Scone",
        "unit_price": 3.00,
        "quantity_sold": 2,
        "subtotal": 6.00,
        "date": "2026-12-01 10:30:00"
    },
    {
        "transaction_id": "TXN3",
        "sku": "DRK002",
        "product_name": "Drip Coffee",
        "unit_price": 2.00,
        "quantity_sold": 1,
        "subtotal": 2.00,
        "date": "2026-12-02 08:15:00"
    }
]

# Save product information to JSON
def save_products():
    os.makedirs(DATA_FOLDER, exist_ok=True)

    product_data = []

    for product in products.values():
        product_data.append({
            "sku": product.sku,
            "name": product.name,
            "category": product.category,
            "unit_price": product.unit_price,
            "quantity": product.quantity,
            "low_stock_threshold": product.low_stock_threshold,
            "active_status": product.active_status
        })

    with open(PRODUCTS_FILE, "w") as file:
        json.dump(product_data, file, indent=4)

# Save sales history to JSON
def save_sales():
    os.makedirs(DATA_FOLDER, exist_ok=True)

    with open(SALES_FILE, "w") as file:
        json.dump(sales_history, file, indent=4)

# Load product information from JSON
def load_products():
    if not os.path.exists(PRODUCTS_FILE):
        print("Products file not found. Using sample products.")
        save_products()
        return

    try:
        with open(PRODUCTS_FILE, "r") as file:
            product_data = json.load(file)

        if not isinstance(product_data, list):
            raise ValueError("Product data must be a list.")

        loaded_products = {}

        for item in product_data:
            if not isinstance(item, dict):
                raise ValueError("Invalid product information.")

            product = Product(
                item["sku"],
                item["name"],
                item["category"],
                item["unit_price"],
                item["quantity"],
                item["low_stock_threshold"],
                item["active_status"]
            )

            if product.sku in loaded_products:
                raise ValueError("Duplicate SKU found in saved data.")

            loaded_products[product.sku] = product

        # Update the existing dictionary rather than replacing it
        products.clear()
        products.update(loaded_products)

        print("Products loaded successfully.")

    except (json.JSONDecodeError, KeyError, TypeError,
            ValueError, OSError) as error:

        print("Could not load products.")
        print("Keeping the existing in-memory product information.")
        print(error)

# Load sales history from JSON
def load_sales():
    if not os.path.exists(SALES_FILE):
        print("Sales file not found. Using sample sales history.")
        save_sales()
        return

    try:
        with open(SALES_FILE, "r") as file:
            loaded_sales = json.load(file)

        if not isinstance(loaded_sales, list):
            raise ValueError("Sales data must be a list.")

        required_fields = [
            "transaction_id",
            "sku",
            "product_name",
            "unit_price",
            "quantity_sold",
            "subtotal",
            "date"
        ]

        for transaction in loaded_sales:
            if not isinstance(transaction, dict):
                raise ValueError("Invalid sales transaction.")

            for field in required_fields:
                if field not in transaction:
                    raise ValueError("Missing sales information.")

        # Update the existing list rather than replacing it
        sales_history.clear()
        sales_history.extend(loaded_sales)

        print("Sales history loaded successfully.")

    except (json.JSONDecodeError, KeyError, TypeError,
            ValueError, OSError) as error:

        print("Could not load sales history.")
        print("Keeping the existing in-memory sales information.")
        print(error)

# Load all saved information
def load_data():
    load_products()
    load_sales()
