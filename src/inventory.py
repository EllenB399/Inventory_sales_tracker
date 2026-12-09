#inventory.py

from datetime import datetime
from models import Product
from transactions import Sale, Restock
from storage import (
    products,
    transactions,
    save_products,
    save_transactions
)

#Normalize SKU input
def normalize_sku(sku):
    return sku.strip().upper()

#Find product using SKU
def find_by_SKU(sku):
    return products.get(normalize_sku(sku))

#Search for products by name
def search_products_by_name(search_text):
    if search_text.strip() == "":
        return []

    search_text = search_text.casefold()
    matching_products = []

    for product in products.values():
        if search_text in product.name.casefold():
            matching_products.append(product)

    return matching_products

#Generate a transaction ID
def generate_transaction_id():
    transaction_number = len(transactions) + 1
    transaction_id = "TXN" + str(transaction_number)

    #Keep checking until an unused ID is found
    while True:
        id_exists = False

        for transaction in transactions:
            if transaction.transaction_id == transaction_id:
                id_exists = True
                break

        if not id_exists:
            return transaction_id

        transaction_number += 1
        transaction_id = "TXN" + str(transaction_number)

#Add a new product
def add_product():
    try:
        sku = normalize_sku(input("Enter new SKU: "))
        name = input("Enter product name: ").strip()
        category = input("Enter product category: ").strip()

        if sku == "":
            raise ValueError("SKU cannot be blank")
        if name == "":
            raise ValueError("Product name cannot be blank")
        if category == "":
            raise ValueError("Category cannot be blank")

        unit_price = float(input("Enter unit price: $ "))
        quantity = int(input("Enter quantity: "))
        low_stock_threshold = int(input("Enter low-stock threshold: "))

        active_input = input(
            "Is the product active? (yes/no): "
        ).strip().lower()

        if active_input not in ["yes", "no"]:
            raise ValueError("Enter yes or no for active status")

        active_status = active_input == "yes"

        if sku in products:
            raise ValueError("A product with this SKU already exists")

        product = Product(
            sku,
            name,
            category,
            unit_price,
            quantity,
            low_stock_threshold,
            active_status
        )

        products[sku] = product
        save_products()
        print("Product successfully added!")

    except (ValueError, TypeError) as error:
        print("Unable to add product:", error)

#Restock an existing product
def restock_product():
    try:
        sku = normalize_sku(input("Enter SKU to restock: "))

        if sku == "":
            raise ValueError("SKU cannot be blank")

        product = find_by_SKU(sku)

        if product is None:
            raise ValueError("Product not found")

        amount = int(input("Enter quantity to add: "))

        if amount <= 0:
            raise ValueError("Restock quantity must be positive")

        transaction_id = generate_transaction_id()
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        restock = Restock(
            transaction_id,
            product.sku,
            product.name,
            amount,
            timestamp
        )

        product.restock(amount)
        transactions.append(restock)

        save_products()
        save_transactions()

        print("Product successfully restocked!")
        print("Transaction ID:", restock.transaction_id)
        print("New quantity:", product.quantity)

    except (ValueError, TypeError) as error:
        print("Unable to restock product:", error)

#Process a sale
def process_sale(sku, sell_quantity, sale_date):
    sku = normalize_sku(sku)

    if sku == "":
        raise ValueError("SKU cannot be blank")

    product = find_by_SKU(sku)

    if product is None:
        raise ValueError("Product not found")

    if not isinstance(sell_quantity, int) or isinstance(sell_quantity, bool):
        raise ValueError("Sale quantity must be a whole number")

    if sell_quantity <= 0:
        raise ValueError("Sale quantity must be positive")

    if not isinstance(sale_date, str) or sale_date.strip() == "":
        raise ValueError("Sale date cannot be blank")

    datetime.strptime(sale_date, "%Y-%m-%d %H:%M:%S")

    if not product.active_status:
        raise ValueError("Product is inactive")

    if sell_quantity > product.quantity:
        raise ValueError("Sale exceeds available inventory")

    transaction_id = generate_transaction_id()

    sale = Sale(
        transaction_id,
        product.sku,
        product.name,
        sell_quantity,
        sale_date,
        product.unit_price
    )

    product.sell(sell_quantity)
    transactions.append(sale)

    save_products()
    save_transactions()

    return sale

#Record a sale using user input
def record_sale():
    try:
        sku = input("Enter SKU to sell: ").strip()

        if sku == "":
            raise ValueError("SKU cannot be blank")

        sell_quantity = int(input("Enter quantity to sell: "))

        sale_date = input(
            "Enter transaction date and time "
            "(YYYY-MM-DD HH:MM:SS): "
        ).strip()

        sale = process_sale(sku, sell_quantity, sale_date)
        product = find_by_SKU(sku)

        print("\n*** Sales Receipt ***")
        print("Transaction ID:", sale.transaction_id)
        print("Product:", sale.product_name)
        print(f"Unit Price: ${sale.unit_price:.2f}")
        print("Quantity Sold:", sale.quantity)
        print(f"Subtotal: ${sale.subtotal:.2f}")
        print("Remaining Quantity:", product.quantity)

    except (ValueError, TypeError) as error:
        print("Unable to process sale:", error)

#Update product information
def update_product():
    try:
        sku = normalize_sku(input("Enter SKU to update: "))

        if sku == "":
            raise ValueError("SKU cannot be blank")

        product = find_by_SKU(sku)

        if product is None:
            raise ValueError("Product not found")

        print("Press Enter to keep the current value.")

        new_name = input(
            f"Product name ({product.name}): "
        ).strip()

        new_category = input(
            f"Category ({product.category}): "
        ).strip()

        new_price = input(
            f"Unit price ({product.unit_price}): "
        ).strip()

        new_threshold = input(
            f"Low-stock threshold ({product.low_stock_threshold}): "
        ).strip()

        new_status = input(
            f"Active status ({product.active_status}): "
        ).strip().lower()

        #Validate all new information before updating the product
        if new_price != "":
            new_price = float(new_price)

            if new_price <= 0:
                raise ValueError("Price must be positive")

        if new_threshold != "":
            new_threshold = int(new_threshold)

            if new_threshold < 0:
                raise ValueError(
                    "Low-stock threshold cannot be negative"
                )

        if new_status != "" and new_status not in ["yes", "no"]:
            raise ValueError("Enter yes or no for active status")

        #Apply changes after validation
        if new_name != "":
            product.name = new_name

        if new_category != "":
            product.category = new_category

        if new_price != "":
            product.unit_price = new_price

        if new_threshold != "":
            product.low_stock_threshold = new_threshold

        if new_status != "":
            product.active_status = new_status == "yes"

        save_products()
        print("Product successfully updated!")

    except (ValueError, TypeError) as error:
        print("Unable to update product:", error)
