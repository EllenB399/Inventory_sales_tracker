#storage.py
#Save and load product and transaction information
import json
from models import Product
from transactions import Sale, Restock

#File locations
PRODUCTS_FILE = "data/products.json"
SALES_FILE = "data/sales.json"

#Sample products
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

#Sample transactions
transactions = [
    Sale(
        "TXN1", "DRK001", "Latte",
        1, "2026-12-01 09:00:00", 3.00
    ),
    Sale(
        "TXN2", "FD001", "Blueberry Scone",
        2, "2026-12-01 10:30:00", 3.00
    ),
    Sale(
        "TXN3", "DRK002", "Drip Coffee",
        1, "2026-12-02 08:15:00", 2.00
    )
]

#Save products to JSON
def save_products():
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
    try:
        with open(PRODUCTS_FILE, "w") as file:
            json.dump(product_data, file, indent=4)
    except OSError as error:
        print("Unable to save products:", error)

#Load products from JSON
def load_products():
    try:
        with open(PRODUCTS_FILE, "r") as file:
            product_data = json.load(file)

        if not isinstance(product_data, list):
            raise ValueError("Product data must be a list")

        loaded_products = {}

        for item in product_data:
            if not isinstance(item, dict):
                raise ValueError("A product row is not a dictionary")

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
                raise ValueError("Duplicate product SKU: " + product.sku)

            loaded_products[product.sku] = product

        #Replace existing products only after all rows load successfully
        products.clear()
        products.update(loaded_products)
        print("Products loaded successfully.")

    except FileNotFoundError:
        print("Product file not found. Using sample products.")
        save_products()
    except (
        json.JSONDecodeError,
        KeyError,
        TypeError,
        ValueError,
        OSError,
        AttributeError
    ) as error:
        print("Unable to load products:", error)
        print("Existing product information was preserved.")

#Save sale and restock transactions to JSON
def save_transactions():
    transaction_data = []

    for transaction in transactions:
        if isinstance(transaction, Sale):
            transaction_data.append({
                "transaction_type": "Sale",
                "transaction_id": transaction.transaction_id,
                "sku": transaction.sku,
                "product_name": transaction.product_name,
                "quantity": transaction.quantity,
                "timestamp": transaction.timestamp,
                "unit_price": transaction.unit_price,
                "subtotal": transaction.subtotal
            })
        elif isinstance(transaction, Restock):
            transaction_data.append({
                "transaction_type": "Restock",
                "transaction_id": transaction.transaction_id,
                "sku": transaction.sku,
                "product_name": transaction.product_name,
                "quantity": transaction.quantity,
                "timestamp": transaction.timestamp
            })

    try:
        with open(SALES_FILE, "w") as file:
            json.dump(transaction_data, file, indent=4)
    except OSError as error:
        print("Unable to save transactions:", error)

#Load sale and restock transactions from JSON
def load_transactions():
    try:
        with open(SALES_FILE, "r") as file:
            transaction_data = json.load(file)

        if not isinstance(transaction_data, list):
            raise ValueError("Transaction data must be a list")

        loaded_transactions = []
        transaction_ids = []

        for item in transaction_data:
            if not isinstance(item, dict):
                raise ValueError("A transaction row is not a dictionary")

            transaction_type = item.get("transaction_type", "Sale")

            #Support older Week 12 field names
            timestamp = item.get("timestamp", item.get("date"))
            quantity = item.get("quantity", item.get("quantity_sold"))

            if transaction_type == "Sale":
                unit_price = item.get("unit_price")

                if unit_price is None:
                    subtotal = float(item["subtotal"])
                    unit_price = subtotal / quantity

                transaction = Sale(
                    item["transaction_id"],
                    item["sku"],
                    item["product_name"],
                    quantity,
                    timestamp,
                    unit_price
                )

            elif transaction_type == "Restock":
                transaction = Restock(
                    item["transaction_id"],
                    item["sku"],
                    item["product_name"],
                    quantity,
                    timestamp
                )

            else:
                raise ValueError(
                    "Unknown transaction type: " + str(transaction_type)
                )

            if transaction.transaction_id in transaction_ids:
                raise ValueError(
                    "Duplicate transaction ID: " + transaction.transaction_id
                )

            transaction_ids.append(transaction.transaction_id)
            loaded_transactions.append(transaction)

        #Replace existing transactions only after all rows load successfully
        transactions.clear()
        transactions.extend(loaded_transactions)
        print("Transactions loaded successfully.")

    except FileNotFoundError:
        print("Transaction file not found. Using sample transactions.")
        save_transactions()
    except (
        json.JSONDecodeError,
        KeyError,
        TypeError,
        ValueError,
        OSError,
        AttributeError,
        ZeroDivisionError
    ) as error:
        print("Unable to load transactions:", error)
        print("Existing transaction information was preserved.")

#Load all saved information
def load_data():
    print("\nLoading inventory information.")
    load_products()
    load_transactions()
