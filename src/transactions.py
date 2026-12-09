#transactions.py
#Store transaction information using inheritance

#Parent class for all transactions
class Transaction:
    #Function for initializing shared transaction information
    def __init__(self, transaction_id, sku, product_name,
                 quantity, timestamp):
        if not isinstance(transaction_id, str) or transaction_id.strip() == "":
            raise ValueError("Transaction ID cannot be empty")
        if not isinstance(sku, str) or sku.strip() == "":
            raise ValueError("SKU cannot be empty")
        if not isinstance(product_name, str) or product_name.strip() == "":
            raise ValueError("Product name cannot be empty")
        if (not isinstance(quantity, int)
                or isinstance(quantity, bool) or quantity <= 0):
            raise ValueError("Transaction quantity must be a positive whole number")
        if not isinstance(timestamp, str) or timestamp.strip() == "":
            raise ValueError("Transaction date cannot be empty")

        self.transaction_id = transaction_id.strip()
        self.sku = sku.strip().upper()
        self.product_name = product_name.strip()
        self.quantity = quantity
        self.timestamp = timestamp.strip()

    #Shared transaction display function
    def display_details(self):
        print("------------------------------------------")
        print("Transaction ID:", self.transaction_id)
        print("Date:", self.timestamp)
        print("SKU:", self.sku)
        print("Product:", self.product_name)
        print("Quantity:", self.quantity)

#Sale subclass
class Sale(Transaction):
    def __init__(self, transaction_id, sku, product_name,
                 quantity, timestamp, unit_price):
        super().__init__(
            transaction_id,
            sku,
            product_name,
            quantity,
            timestamp
        )
        if (not isinstance(unit_price, (int, float))
                or isinstance(unit_price, bool) or unit_price <= 0):
            raise ValueError("Unit price must be a positive number")

        self.unit_price = float(unit_price)
        self.subtotal = self.unit_price * self.quantity

    #Display sale information
    def display_details(self):
        super().display_details()
        print("Transaction Type: Sale")
        print(f"Unit Price: ${self.unit_price:.2f}")
        print(f"Subtotal: ${self.subtotal:.2f}")

#Restock subclass
class Restock(Transaction):
    def __init__(self, transaction_id, sku, product_name,
                 quantity, timestamp):
        super().__init__(
            transaction_id,
            sku,
            product_name,
            quantity,
            timestamp
        )

    #Display restock information
    def display_details(self):
        super().display_details()
        print("Transaction Type: Restock")
        print("Stock Added:", self.quantity)
