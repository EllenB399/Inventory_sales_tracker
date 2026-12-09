#models.py
#Product class

class Product:
    # Function for initializing product information
    def __init__(self, sku, name, category, unit_price,
                 quantity, low_stock_threshold, active_status):
        if not isinstance(sku, str) or sku.strip() == "":
            raise ValueError("SKU cannot be empty")
        if not isinstance(name, str) or name.strip() == "":
            raise ValueError("Product name cannot be empty")
        if not isinstance(category, str) or category.strip() == "":
            raise ValueError("Category cannot be empty")
        if (not isinstance(unit_price, (int, float))
                or isinstance(unit_price, bool) or unit_price <= 0):
            raise ValueError("Price must be a positive number")
        if (not isinstance(quantity, int)
                or isinstance(quantity, bool) or quantity < 0):
            raise ValueError("Quantity must be a non-negative whole number")
        if (not isinstance(low_stock_threshold, int)
                or isinstance(low_stock_threshold, bool)
                or low_stock_threshold < 0):
            raise ValueError("Low-stock threshold must be a non-negative whole number")
        if not isinstance(active_status, bool):
            raise ValueError("Active status must be True or False")

        self.sku = sku.strip().upper()
        self.name = name.strip()
        self.category = category.strip()
        self.unit_price = float(unit_price)
        self.quantity = quantity
        self.low_stock_threshold = low_stock_threshold
        self.active_status = active_status

    #Function for validating quantity
    def validate_quantity(self, quantity):
        if (not isinstance(quantity, int)
                or isinstance(quantity, bool) or quantity <= 0):
            raise ValueError("Quantity must be a positive whole number")

    #Function for restocking product
    def restock(self, amount):
        self.validate_quantity(amount)
        self.quantity += amount

    #Function for recording a sale
    def sell(self, amount):
        self.validate_quantity(amount)
        if not self.active_status:
            raise ValueError("Product is inactive")
        if amount > self.quantity:
            raise ValueError("Sale exceeds available inventory")
        self.quantity -= amount

    #Function for checking low-stock status
    def is_low_stock(self):
        return self.quantity <= self.low_stock_threshold
