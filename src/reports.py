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

# Display products that are low in stock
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
