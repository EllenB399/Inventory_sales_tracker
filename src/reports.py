#reports.py
# Functions for displaying inventory and sales reports

from storage import products, sales_history


# Function for displaying complete inventory report
def display_inventory():
    print("\n*** Inventory Report ***")
    print("------------------------------------------")

    for product in products.values():
        print(f"SKU: {product.sku}")
        print(f"Name: {product.name}")
        print(f"Category: {product.category}")
        print(f"Unit Price: ${product.unit_price:.2f}")
        print(f"Quantity: {product.quantity}")
        print(f"Low Stock Threshold: {product.low_stock_threshold}")
        print(f"Active Status: {product.active_status}")
        print("------------------------------------------")

    total_products = len(products)
    total_units = 0
    inventory_value = 0

    for product in products.values():
        total_units += product.quantity
        inventory_value += product.unit_price * product.quantity

    print(f"Total Products: {total_products}")
    print(f"Total Units: {total_units}")
    print(f"Total Inventory Value: ${inventory_value:.2f}")


# Function for displaying low-stock report
def display_low_stock_report():
    print("\n*** Low Stock Report ***")
    print("------------------------------------------")
    low_stock_count = 0

    for product in products.values():
        # Use Product class method to check low-stock status
        if product.is_low_stock():
            print(f"SKU: {product.sku}")
            print(f"Name: {product.name}")
            print(f"Quantity: {product.quantity}")
            print(
                f"Low Stock Threshold: "
                f"{product.low_stock_threshold}"
            )
            print("------------------------------------------")
            low_stock_count += 1

    if low_stock_count == 0:
        print("No products are currently low in stock.")

    print(f"Total Low Stock Products: {low_stock_count}")


# Function for getting transaction date
def get_transaction_date(transaction):
    return transaction["date"]

# Function for displaying chronological sales history
def display_sales_history():
    print("\n*** Sales History Report ***")
    print("------------------------------------------")

    chronological_sales = sorted(
        sales_history,
        key=get_transaction_date
    )

    total_sales = 0

    if not chronological_sales:
        print("No sales transactions recorded.")
        return

    for transaction in chronological_sales:
        print(f"Transaction ID: {transaction['transaction_id']}")
        print(f"Date: {transaction['date']}")
        print(f"SKU: {transaction['sku']}")
        print(f"Product: {transaction['product_name']}")
        print(f"Unit Price: ${transaction['unit_price']:.2f}")
        print(f"Quantity Sold: {transaction['quantity_sold']}")
        print(f"Subtotal: ${transaction['subtotal']:.2f}")
        print("------------------------------------------")

        total_sales += transaction["subtotal"]

    print(f"Total Transactions: {len(sales_history)}")
    print(f"Total Sales Revenue: ${total_sales:.2f}")
