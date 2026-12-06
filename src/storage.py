#storage.py

#Store product and sales information

from models import Product

# Store product information using Product objects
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

# Store sales transactions in a list of dictionaries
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
