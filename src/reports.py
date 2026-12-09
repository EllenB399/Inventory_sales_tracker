#reports.py
#Functions for displaying inventory and transaction reports
from storage import products, transactions
from transactions import Sale

#Display all inventory
def display_inventory():
    print("\n*** Inventory Report ***")

    if not products:
        print("No products found.")
        return

    total_units = 0
    total_inventory_value = 0

    for product in products.values():
        product_value = product.unit_price * product.quantity
        total_units += product.quantity
        total_inventory_value += product_value

        print("------------------------------------------")
        print("SKU:", product.sku)
        print("Name:", product.name)
        print("Category:", product.category)
        print(f"Unit Price: ${product.unit_price:.2f}")
        print("Quantity:", product.quantity)
        print("Low-Stock Threshold:", product.low_stock_threshold)
        print("Active:", product.active_status)
        print(f"Inventory Value: ${product_value:.2f}")

    print("------------------------------------------")
    print("Total Products:", len(products))
    print("Total Units:", total_units)
    print(f"Total Inventory Value: ${total_inventory_value:.2f}")

#Display products that are low in stock
def display_low_stock_report():
    print("\n*** Low-Stock Report ***")

    low_stock_products = []

    for product in products.values():
        if product.is_low_stock():
            low_stock_products.append(product)

    if not low_stock_products:
        print("There are no low-stock products.")
        return

    for product in low_stock_products:
        print("------------------------------------------")
        print("SKU:", product.sku)
        print("Product:", product.name)
        print("Current Quantity:", product.quantity)
        print("Low-Stock Threshold:", product.low_stock_threshold)

#Recursively calculate the total quantity sold
def calculate_total_quantity_sold(transaction_list):
    #Base case: an empty list means there are no more transactions
    if len(transaction_list) == 0:
        return 0

    #Recursive case: process the first transaction,
    #then call this function again with the remaining transactions
    first_transaction = transaction_list[0]
    remaining_transactions = transaction_list[1:]

    if isinstance(first_transaction, Sale):
        return (
            first_transaction.quantity
            + calculate_total_quantity_sold(remaining_transactions)
        )

    #Restock transactions are not included in quantity sold
    return calculate_total_quantity_sold(remaining_transactions)

#Helper function for sorting transactions by date
def get_transaction_timestamp(transaction):
    return transaction.timestamp

#Display sales and restock history
def display_sales_history():
    print("\n*** Transaction History Report ***")

    if not transactions:
        print("No transaction history found.")
        return

    sorted_transactions = sorted(
        transactions,
        key=get_transaction_timestamp
    )

    total_sales_revenue = 0
    standard_total_quantity = 0

    for transaction in sorted_transactions:
        #Calls the correct display_details() method
        transaction.display_details()

        if isinstance(transaction, Sale):
            total_sales_revenue += transaction.subtotal

            #Standard loop calculation of quantity sold
            standard_total_quantity += transaction.quantity

    #Recursive calculation of quantity sold
    recursive_total_quantity = calculate_total_quantity_sold(
        sorted_transactions
    )

    print("------------------------------------------")
    print("Total Transactions:", len(transactions))
    print(f"Total Sales Revenue: ${total_sales_revenue:.2f}")
    print("Standard Total Quantity Sold:", standard_total_quantity)
    print("Recursive Total Quantity Sold:", recursive_total_quantity)

    #Acceptance check: both calculation methods must match
    assert standard_total_quantity == recursive_total_quantity, (
        "Error: Recursive and standard quantity totals do not match"
    )

    print("Quantity totals match!")

#Display total sales revenue and units sold
def display_sales_summary():
    print("\n*** Sales Summary Report ***")

    total_sales_revenue = 0
    total_units_sold = 0
    total_sales_transactions = 0

    for transaction in transactions:
        if isinstance(transaction, Sale):
            total_sales_revenue += transaction.subtotal
            total_units_sold += transaction.quantity
            total_sales_transactions += 1

    if total_sales_transactions == 0:
        print("No sales transactions found.")
        return

    print("Number of Sales:", total_sales_transactions)
    print("Total Units Sold:", total_units_sold)
    print(f"Total Revenue: ${total_sales_revenue:.2f}")

#Display sales totals for each product
def display_sales_by_product():
    print("\n*** Sales by Product Report ***")

    product_sales = {}

    for transaction in transactions:
        if isinstance(transaction, Sale):
            sku = transaction.sku

            if sku not in product_sales:
                product_sales[sku] = {
                    "name": transaction.product_name,
                    "quantity": 0,
                    "revenue": 0
                }

            product_sales[sku]["quantity"] += transaction.quantity
            product_sales[sku]["revenue"] += transaction.subtotal

    if not product_sales:
        print("No sales transactions found.")
        return

    for sku, sales_data in product_sales.items():
        print("------------------------------------------")
        print("SKU:", sku)
        print("Product:", sales_data["name"])
        print("Units Sold:", sales_data["quantity"])
        print(f"Revenue: ${sales_data['revenue']:.2f}")

#Display sales totals for each product category
def display_sales_by_category():
    print("\n*** Sales by Category Report ***")

    category_sales = {}

    for transaction in transactions:
        if isinstance(transaction, Sale):
            product = products.get(transaction.sku)

            if product is None:
                category = "Unknown"
            else:
                category = product.category

            if category not in category_sales:
                category_sales[category] = {
                    "quantity": 0,
                    "revenue": 0
                }

            category_sales[category]["quantity"] += transaction.quantity
            category_sales[category]["revenue"] += transaction.subtotal

    if not category_sales:
        print("No sales transactions found.")
        return

    for category, sales_data in category_sales.items():
        print("------------------------------------------")
        print("Category:", category)
        print("Units Sold:", sales_data["quantity"])
        print(f"Revenue: ${sales_data['revenue']:.2f}")

#Display the best-selling product
def display_best_selling_product():
    print("\n*** Best-Selling Product Report ***")

    product_sales = {}

    for transaction in transactions:
        if isinstance(transaction, Sale):
            sku = transaction.sku

            if sku not in product_sales:
                product_sales[sku] = {
                    "name": transaction.product_name,
                    "quantity": 0
                }

            product_sales[sku]["quantity"] += transaction.quantity

    if not product_sales:
        print("No sales transactions found.")
        return

    #Find the highest number of units sold
    highest_quantity = 0

    for sales_data in product_sales.values():
        if sales_data["quantity"] > highest_quantity:
            highest_quantity = sales_data["quantity"]

    print("Best-selling product(s):")
    print("Units Sold:", highest_quantity)

    #Tie rule: display every product with the highest quantity sold
    for sku, sales_data in product_sales.items():
        if sales_data["quantity"] == highest_quantity:
            print("------------------------------------------")
            print("SKU:", sku)
            print("Product:", sales_data["name"])
            print("Units Sold:", sales_data["quantity"])
