#inventory.py
#Functions for managing products and inventory

from datetime import datetime
from models import Product
from storage import (
    products,
    sales_history,
    save_products,
    save_sales
)

#Function for normalizing SKU
def normalize_sku(sku):
    return sku.strip().upper()

#Function for finding product by SKU
def find_by_SKU(sku):
    sku = normalize_sku(sku)
    return products.get(sku)

#Function for searching products by name
def search_products_by_name(search_text):
    search_text = search_text.strip().casefold()

    if search_text == "":
        print("Search cannot be empty.")
        return []

    results = []

    for product in products.values():
        if search_text in product.name.casefold():
            results.append(product)

    return results


# Function for adding product
def add_product():
    try:
        sku = normalize_sku(input("Enter new SKU: "))

        while find_by_SKU(sku) is not None:
            print("Error: Duplicate SKU. Please enter a unique SKU.")
            sku = normalize_sku(input("Enter new SKU: "))

        name = input("Enter product name: ").strip()
        category = input("Enter product category: ").strip()

        # Validate numeric price input
        try:
            price = float(input("Enter unit price: $ "))
        except ValueError:
            raise ValueError("Please enter a valid numeric price.")

        # Validate numeric quantity input
        try:
            quantity = int(input("Enter quantity: "))
        except ValueError:
            raise ValueError("Please enter a valid whole number for quantity.")

        # Validate low-stock threshold
        try:
            low_stock_threshold = int(
                input("Enter low-stock threshold: ")
            )
        except ValueError:
            raise ValueError("Please enter a valid whole number for threshold.")

        active_input = input(
            "Is the product active? (yes/no): "
        ).strip().casefold()

        if active_input == "yes":
            active_status = True
        elif active_input == "no":
            active_status = False
        else:
            raise ValueError("Please enter yes or no.")

        new_product = Product(
            sku,
            name,
            category,
            price,
            quantity,
            low_stock_threshold,
            active_status
        )

        # Add product using SKU as dictionary key
        products[sku] = new_product

        # Save updated product information
        save_products()

        print("Product successfully added!")
        return new_product

    except ValueError as error:
        print(f"Error: {error}")
        return None


# Function for restocking
def restock_product():
    try:
        sku = normalize_sku(input("Enter SKU to restock: "))
        product = find_by_SKU(sku)

        if product is None:
            raise ValueError("Product not found")

        quantity_before = product.quantity

        # Validate numeric restock input
        try:
            amount = int(input("Enter restock quantity: "))
        except ValueError:
            raise ValueError("Please enter a valid whole number.")

        # Use Product class method to restock
        product.restock(amount)
        quantity_after = product.quantity

        # Save updated product information
        save_products()

        print(f"Quantity before restock: {quantity_before}")
        print(f"Quantity after restock: {quantity_after}")

        return quantity_before, quantity_after

    except ValueError as error:
        print(f"Error: {error}")
        return None


# Function for processing a sale transaction
def process_sale(sku, sell_quantity, sale_date):
    sku = normalize_sku(sku)
    product = find_by_SKU(sku)

    if product is None:
        raise ValueError("Product not found")

    # Validate transaction date
    try:
        datetime.strptime(sale_date, "%Y-%m-%d %H:%M:%S")
    except ValueError:
        raise ValueError("Invalid date. Use YYYY-MM-DD HH:MM:SS.")

    # Calculate subtotal before changing inventory
    subtotal = product.unit_price * sell_quantity

    # Use Product class method to record sale
    product.sell(sell_quantity)

    # Create sales transaction
    transaction_number = len(sales_history) + 1
    transaction_id = "TXN" + str(transaction_number)

    transaction = {
        "transaction_id": transaction_id,
        "sku": product.sku,
        "product_name": product.name,
        "unit_price": product.unit_price,
        "quantity_sold": sell_quantity,
        "subtotal": subtotal,
        "date": sale_date
    }

    # Add transaction to sales history
    sales_history.append(transaction)

    # Save updated inventory and sales information
    save_products()
    save_sales()

    return transaction


# Function for recording sale
def record_sale():
    try:
        sku = normalize_sku(input("Enter SKU to sell: "))
        product = find_by_SKU(sku)

        if product is None:
            raise ValueError("Product not found")

        # Validate numeric sale input
        try:
            sell_quantity = int(input("Enter quantity to sell: "))
        except ValueError:
            raise ValueError("Please enter a valid whole number.")

        # Get transaction date
        sale_date = input(
            "Enter transaction date and time "
            "(YYYY-MM-DD HH:MM:SS): "
        ).strip()

        # Process sale and create transaction
        transaction = process_sale(
            sku,
            sell_quantity,
            sale_date
        )

        print("\n*** Sales Receipt ***")
        print(f"Transaction ID: {transaction['transaction_id']}")
        print(f"Product: {transaction['product_name']}")
        print(f"Unit Price: ${transaction['unit_price']:.2f}")
        print(f"Quantity Sold: {transaction['quantity_sold']}")
        print(f"Subtotal: ${transaction['subtotal']:.2f}")
        print(f"Remaining Quantity: {product.quantity}")

        return transaction["subtotal"]

    except ValueError as error:
        print(f"Error: {error}")
        return None


# Function for updating product
def update_product():
    try:
        sku = normalize_sku(input("Enter SKU to update: "))
        product = find_by_SKU(sku)

        if product is None:
            raise ValueError("Product not found.")

        print("\n*** Update Product ***")
        print("Press Enter to keep the current value.")

        # Collect new product information
        new_name = input("Enter new product name: ").strip()
        new_category = input("Enter new category: ").strip()
        new_price = input("Enter new unit price: ").strip()
        new_quantity = input("Enter new quantity: ").strip()
        new_threshold = input(
            "Enter new low-stock threshold: "
        ).strip()
        new_status = input(
            "Enter active status (yes/no): "
        ).strip().casefold()

        # Validate new information before updating product
        if new_price != "":
            try:
                price = float(new_price)
            except ValueError:
                raise ValueError("Please enter a valid numeric price.")

            if price <= 0:
                raise ValueError("Price must be positive.")

        if new_quantity != "":
            try:
                quantity = int(new_quantity)
            except ValueError:
                raise ValueError("Please enter a valid whole number.")

            if quantity < 0:
                raise ValueError("Quantity cannot be negative.")

        if new_threshold != "":
            try:
                threshold = int(new_threshold)
            except ValueError:
                raise ValueError("Please enter a valid whole number.")

            if threshold < 0:
                raise ValueError("Threshold cannot be negative.")

        if new_status not in ["", "yes", "no"]:
            raise ValueError("Please enter yes or no.")

        # Apply changes after all entries are validated
        if new_name != "":
            product.name = new_name

        if new_category != "":
            product.category = new_category

        if new_price != "":
            product.unit_price = price

        if new_quantity != "":
            product.quantity = quantity

        if new_threshold != "":
            product.low_stock_threshold = threshold

        if new_status == "yes":
            product.active_status = True
        elif new_status == "no":
            product.active_status = False

        # Save updated product information
        save_products()

        print("Product successfully updated!")
        return product

    except ValueError as error:
        print(f"Error: {error}")
        return None
