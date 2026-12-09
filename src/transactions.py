#transactions.py
#Store transaction information using inheritance
#Parent class for all transactions
class Transaction:
    #Function for initializing shared transaction information
    def __init__(self, transaction_id, sku, product_name,
                 quantity, timestamp):
        if transaction_id.strip() == "":
            raise ValueError("Transaction ID cannot be empty")
        if sku.strip() == "":
            raise ValueError("SKU cannot be empty")
        if product_name.strip() == "":
            raise ValueError("Product name cannot be empty")
        if quantity <= 0:
            raise ValueError("Quantity must be positive")
        self.transaction_id = transaction_id
        self.sku = sku
        self.product_name = product_name
        self.quantity = quantity
        self.timestamp = timestamp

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
    #Function for initializing sale information
    def __init__(self, transaction_id, sku, product_name,
                 quantity, timestamp, unit_price):
        super().__init__(
            transaction_id, sku, product_name,
            quantity, timestamp
        )
        if unit_price <= 0:
            raise ValueError("Unit price must be positive")
        self.unit_price = unit_price
        self.subtotal = self.unit_price * self.quantity

    #Display sale-specific information
    def display_details(self):
        super().display_details()
        print("Transaction Type: Sale")
        print(f"Unit Price: ${self.unit_price:.2f}")
        print(f"Subtotal: ${self.subtotal:.2f}")

#Restock subclass
class Restock(Transaction):
    #Function for initializing restock information
    def __init__(self, transaction_id, sku, product_name,
                 quantity, timestamp):
        super().__init__(
            transaction_id, sku, product_name,
            quantity, timestamp
        )

    #Display restock-specific information
    def display_details(self):
        super().display_details()
        print("Transaction Type: Restock")
        print("Stock Added:", self.quantity)
