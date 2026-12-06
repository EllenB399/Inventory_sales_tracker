#WEEK 10

#Product class
class Product:
    #Function for initializing product information
    def __init__(self, sku, name, category, unit_price,
                 quantity, low_stock_threshold, active_status):
        if sku.strip() == "":
            raise ValueError("SKU cannot be empty")
        if name.strip() == "":
            raise ValueError("Product name cannot be empty")
        if category.strip() == "":
            raise ValueError("Category cannot be empty")
        if unit_price <= 0:
            raise ValueError("Price must be positive")
        if quantity < 0:
            raise ValueError("Quantity cannot be negative")
        if low_stock_threshold < 0:
            raise ValueError("Low-stock threshold cannot be negative")
        self.sku = sku
        self.name = name
        self.category = category
        self.unit_price = unit_price
        self.quantity = quantity
        self.low_stock_threshold = low_stock_threshold
        self.active_status = active_status
    #Function for validating quantity
    def validate_quantity(self, quantity):
        if quantity <= 0:
            raise ValueError("Quantity must be positive")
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

#Store product information using Product objects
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

#Store sales transactions in a list of dictionaries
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

#Function for adding product
def add_product():
    try:
        sku = normalize_sku(input("Enter new SKU: "))
        while find_by_SKU(sku) is not None:
            print("Error: Duplicate SKU. Please enter a unique SKU.")
            sku = normalize_sku(input("Enter new SKU: "))
        name = input("Enter product name: ").strip()
        category = input("Enter product category: ").strip()
        #Validate numeric price input
        try:
            price = float(input("Enter unit price: $ "))
        except ValueError:
            raise ValueError("Please enter a valid numeric price.")
        #Validate numeric quantity input
        try:
            quantity = int(input("Enter quantity: "))
        except ValueError:
            raise ValueError("Please enter a valid whole number for quantity.")
        #Validate low-stock threshold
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

        #Add product using SKU as dictionary key
        products[sku] = new_product
        print("Product successfully added!")
        return new_product
    except ValueError as error:
        print(f"Error: {error}")
        return None

#Function for restocking
def restock_product():
    try:
        sku = normalize_sku(input("Enter SKU to restock: "))
        product = find_by_SKU(sku)
        if product is None:
            raise ValueError("Product not found")
        quantity_before = product.quantity
        #Validate numeric restock input
        try:
            amount = int(input("Enter restock quantity: "))
        except ValueError:
            raise ValueError("Please enter a valid whole number.")
        #Use Product class method to restock
        product.restock(amount)
        quantity_after = product.quantity
        print(f"Quantity before restock: {quantity_before}")
        print(f"Quantity after restock: {quantity_after}")
        return quantity_before, quantity_after
    except ValueError as error:
        print(f"Error: {error}")
        return None

#Function for processing a sale transaction
def process_sale(sku, sell_quantity, sale_date):
    from datetime import datetime
    product = find_by_SKU(sku)
    if product is None:
        raise ValueError("Product not found")
    #Validate transaction date
    try:
        datetime.strptime(sale_date, "%Y-%m-%d %H:%M:%S")
    except ValueError:
        raise ValueError("Invalid date. Use YYYY-MM-DD HH:MM:SS.")
    #Calculate subtotal before changing inventory
    subtotal = product.unit_price * sell_quantity
    #Use Product class method to record sale
    #Inventory is only changed if the sale is valid
    product.sell(sell_quantity)
    #Create sales transaction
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

    #Add transaction to sales history
    sales_history.append(transaction)
    return transaction

#Function for recording sale
def record_sale():
    try:
        sku = input("Enter SKU to sell: ")
        product = find_by_SKU(sku)
        if product is None:
            raise ValueError("Product not found")
        #Validate numeric sale input
        try:
            sell_quantity = int(input("Enter quantity to sell: "))
        except ValueError:
            raise ValueError("Please enter a valid whole number.")
        #Get transaction date
        sale_date = input(
            "Enter transaction date and time "
            "(YYYY-MM-DD HH:MM:SS): "
        ).strip()
        #Process sale and create transaction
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

#Function for displaying complete inventory report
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

#Function for displaying low-stock report
def display_low_stock_report():
    print("\n*** Low Stock Report ***")
    print("------------------------------------------")
    low_stock_count = 0
    for product in products.values():
        #Use Product class method to check low-stock status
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

#Function for getting transaction date
def get_transaction_date(transaction):
    return transaction["date"]

#Function for displaying chronological sales history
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

#Function for updating product
def update_product():
    try:
        sku = normalize_sku(input("Enter SKU to update: "))
        product = find_by_SKU(sku)
        if product is None:
            raise ValueError("Product not found.")
        print("\n*** Update Product ***")
        print("Press Enter to keep the current value.")

        #Collect new product information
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

        #Validate new information before updating product
        if new_name != "" and not new_name:
            raise ValueError("Product name cannot be empty")
        if new_category != "" and not new_category:
            raise ValueError("Category cannot be empty")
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

        #Apply changes after all entries are validated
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
        print("Product successfully updated!")
        return product
    except ValueError as error:
        print(f"Error: {error}")
        return None

#Function for displaying menu
def display_menu():
    print("\n*** Menu Actions ***")
    print("1. Add Product")
    print("2. Find Product by SKU")
    print("3. Search Product by Name")
    print("4. Restock Product")
    print("5. Sale Transaction")
    print("6. Update Product")
    print("7. Complete Inventory Report")
    print("8. Low Stock Report")
    print("9. Sales History Report")
    print("10. Exit")

#Function for repeating command line menu
def main():
    while True:
        display_menu()
        choice = input("Enter your choice (1-10): ").strip()
        if choice == "1":
            add_product()
        elif choice == "2":
            sku = input("Enter SKU to find: ")
            product = find_by_SKU(sku)
            if product is not None:
                print("\n*** Product Found ***")
                print(f"SKU: {product.sku}")
                print(f"Name: {product.name}")
                print(f"Category: {product.category}")
                print(f"Unit Price: ${product.unit_price:.2f}")
                print(f"Quantity: {product.quantity}")
                print(
                    f"Low Stock Threshold: "
                    f"{product.low_stock_threshold}"
                )
                print(f"Active Status: {product.active_status}")
            else:
                print("Product not found.")
        elif choice == "3":
            search_text = input("Enter product name or keyword: ")
            results = search_products_by_name(search_text)
            if results:
                print("\n*** Search Results ***")
                for product in results:
                    print("------------------------------------------")
                    print(f"SKU: {product.sku}")
                    print(f"Name: {product.name}")
                    print(f"Category: {product.category}")
                    print(f"Unit Price: ${product.unit_price:.2f}")
                    print(f"Quantity: {product.quantity}")
            elif search_text.strip() != "":
                print("No matching products found.")
        elif choice == "4":
            restock_product()
        elif choice == "5":
            record_sale()
        elif choice == "6":
            update_product()
        elif choice == "7":
            display_inventory()
        elif choice == "8":
            display_low_stock_report()
        elif choice == "9":
            display_sales_history()
        elif choice == "10":
            print("Exiting Program.")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 10.")
#Start program only when this file is run directly
if __name__ == "__main__":
    main()
