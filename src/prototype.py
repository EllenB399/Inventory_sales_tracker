#Ellen Buckingham, prototype.py for Inventory_sales_tracker.

##Prototype for Week 2
#store the product's information
product_name = "Latte"
product_price = 3.00
product_quantity = 2
#calculate the subtotal
product_subtotal = product_price * product_quantity
#display the subtotal
print(f"Product Name: {product_name}")
print(f"Product Price: ${product_price:.2f}")
print(f"Product Quantity: {product_quantity}")
print(f"Product Subtotal: ${product_subtotal:.2f}")

##Prototype for Week 3
#Store 3 product's information

#product1 information
product1_SKU = "DRK001"
product1_name = "Latte"
product1_category = "Drink"
product1_unit_price = 3.00
product1_quantity = 2
product1_low_stock_threshold = 3
product1_active_status = True
#product2 information
product2_SKU = "DRK002"
product2_name = "Drip Coffee"
product2_category = "Drink"
product2_unit_price = 2.00
product2_quantity = 20
product2_low_stock_threshold = 5
product2_active_status = True
#product3 information
product3_SKU = "FD001"
product3_name = "Blueberry Scone"
product3_category = "Food"
product3_unit_price = 3.00
product3_quantity = 8
product3_low_stock_threshold = 2
product3_active_status = True

#Display an Inventory Line
print("Inventory for Product 1:")
print(f"{product1_SKU} | {product1_name} | ${product1_unit_price:.2f} | Qty: {product1_quantity}")
print("------------------------")
#Restock one item
print(f"Quantity Before Restock: {product1_quantity}")
print("Amount to Restock: 5")
product1_quantity = product1_quantity + 5
print(f"Latte Quantity after Restock: {product1_quantity}")
print("------------------------")
#Sell one item
sell_quantity = 2
subtotal = product1_unit_price * sell_quantity
product1_quantity = product1_quantity - sell_quantity
#Display Subtotal
print("Sale")
print(f"Item Sold: {product1_name}")
print(f"Unit Price: ${product1_unit_price:.2f}")
print(f"Quantity Sold: {sell_quantity}")
print(f"Subtotal: ${product1_unit_price:.2f} x {sell_quantity} = ${subtotal:.2f}")
print(f"Remaining Latte Quantity: {product1_quantity}")

##Prototype for Week 4

#product1 information
product1_SKU = "DRK001"
product1_name = "Latte"
product1_category = "Drink"
product1_unit_price = 3.00
product1_quantity = 2
product1_low_stock_threshold = 3
product1_active_status = True

#product2 information
product2_SKU = "DRK002"
product2_name = "Drip Coffee"
product2_category = "Drink"
product2_unit_price = 2.00
product2_quantity = 20
product2_low_stock_threshold = 5
product2_active_status = True

#product3 information
product3_SKU = "FD001"
product3_name = "Blueberry Scone"
product3_category = "Food"
product3_unit_price = 3.00
product3_quantity = 8
product3_low_stock_threshold = 2
product3_active_status = True

#Display an Inventory Line
print("Inventory for Product 1:")
print(f"{product1_SKU} | {product1_name} | ${product1_unit_price:.2f} | Qty: {product1_quantity}")
print("------------------------")

#Restock one item
print(f"Quantity Before Restock: {product1_quantity}")
print("Amount to Restock: 0")
product1_quantity = product1_quantity + 0
print(f"Latte Quantity after Restock: {product1_quantity}")
print("------------------------")

    #Sell one item
sell_quantity = int(input("Please enter a sell quantity: "))
subtotal = product1_unit_price * sell_quantity
if sell_quantity > product1_quantity:
    print(f"Error: Sale larger than available quantity")
else:
    product1_quantity = product1_quantity - sell_quantity
    #Display Subtotal
    print("Sale")
    print(f"Item Sold: {product1_name}")
    print(f"Unit Price: ${product1_unit_price:.2f}")
    print(f"Quantity Sold: {sell_quantity}")
    print(f"Subtotal: ${product1_unit_price:.2f} x {sell_quantity} = ${subtotal:.2f}")
    print(f"Remaining Latte Quantity: {product1_quantity}")

#Add a new product
new_productSKU= input("Please input a new SKU:")
if new_productSKU == "":
    print("Error: Empty SKU")
elif new_productSKU == product1_SKU or new_productSKU == product2_SKU or new_productSKU==product3_SKU:
    print("Error: Duplicate SKU")
else:
    new_productSKU = new_productSKU
    print(f"New SKU: {new_productSKU}")
new_productName= input("Please input a new product name:")
if new_productName == "":
    print("Error: Empty Name")
else:
    new_productName = new_productName
    print(f"New Name: {new_productName}")
new_productCategory= input("Please input a new product category:")
if new_productCategory == "":
    print("Error: Empty Category")
else:
    new_productCategory = new_productCategory
    print(f"New Category: {new_productCategory}")
new_productUnitPrice= int(input("Please input a new unit price:"))
if new_productUnitPrice <= 0:
    print("Error: Unit Price Must Be Positive")
else:
    new_productUnitPrice = new_productUnitPrice
    print(f"New Unit Price: {new_productUnitPrice}")
new_productQuantity= int(input("Please input a new quantity:"))
if new_productQuantity < 0:
    print("Error: Quantity Must Be Nonnegative")
else:
    new_productQuantity = new_productQuantity
    print(f"New Quantity: {new_productQuantity}")

##Repeating Command Line Menu for Week 6
#Store product information
products = [
    {
        "sku": "DRK001",
        "name": "Latte",
        "category": "Drink",
        "unit_price": 3.00,
        "quantity": 2,
        "low_stock_threshold": 3,
        "active_status": True
    },
    {
        "sku": "DRK002",
        "name": "Drip Coffee",
        "category": "Drink",
        "unit_price": 2.00,
        "quantity": 20,
        "low_stock_threshold": 5,
        "active_status": True
    },
    {
        "sku": "FD001",
        "name": "Blueberry Scone",
        "category": "Food",
        "unit_price": 3.00,
        "quantity": 8,
        "low_stock_threshold": 2,
        "active_status": True
    }
]
#Function for find by SKU
def find_by_SKU(sku):
    for product in products:
        if product["sku"] == sku:
            return product
    return None
#Function for product validation
def validate_product(sku, name, category, price, quantity):
    if sku == "":
        raise ValueError("SKU cannot be empty")
    if find_by_SKU(sku) is not None:
        raise ValueError("Duplicate SKU")
    if name == "":
        raise ValueError("Product name cannot be empty")
    if category == "":
        raise ValueError("Category cannot be empty")
    if price <= 0:
        raise ValueError("Price must be positive")
    if quantity < 0:
        raise ValueError("Quantity cannot be negative")
    return True
#Function for quantity validation
def validate_quantity(quantity):
    if quantity <= 0:
        raise ValueError("Quantity must be positive")
    return True
#Function for adding product
def add_product():
    try:
        sku = input("Enter new SKU: ")

        while find_by_SKU(sku) is not None:
            print("Error: Duplicate SKU. Please enter a unique SKU.")
            sku = input("Enter new SKU: ")

        name = input("Enter product name: ")
        category = input("Enter product category: ")
        price = float(input("Enter unit price: "))
        quantity = int(input("Enter quantity: "))
        validate_product(sku, name, category, price, quantity)
        new_product = {
            "sku": sku,
            "name": name,
            "category": category,
            "unit_price": price,
            "quantity": quantity,
            "low_stock_threshold": 3,
            "active_status": True
        }
        products.append(new_product)
        print("Product successfully added!")
        return new_product
    except ValueError as error:
        print(f"Error: {error}")
        return None
#Function for restocking
def restock_product():
    try:
        sku = input("Enter SKU to restock: ")
        product = find_by_SKU(sku)
        if product is None:
            raise ValueError("Product not found")
        quantity_before = product["quantity"]
        amount = int(input("Enter restock quantity: "))
        if amount <= 0:
            raise ValueError("Restock quantity must be positive")
        product["quantity"] += amount
        quantity_after = product["quantity"]
        print(f"Quantity before restock: {quantity_before}")
        print(f"Quantity after restock: {quantity_after}")
        return quantity_before, quantity_after
    except ValueError as error:
        print(f"Error: {error}")
        return None
#Function for recording sale
def record_sale():
    try:
        sku = input("Enter SKU to sell: ")
        product = find_by_SKU(sku)
        if product is None:
            raise ValueError("Product not found")
        if not product["active_status"]:
            raise ValueError("Product is inactive")
        sell_quantity = int(input("Enter quantity to sell: "))
        validate_quantity(sell_quantity)
        if sell_quantity > product["quantity"]:
            raise ValueError("Sale exceeds available inventory")
        subtotal = product["unit_price"] * sell_quantity
        product["quantity"] -= sell_quantity
        print("\n*** Sales Receipt ***")
        print(f"Product: {product['name']}")
        print(f"Unit Price: ${product['unit_price']:.2f}")
        print(f"Quantity Sold: {sell_quantity}")
        print(f"Subtotal: ${subtotal:.2f}")
        print(f"Remaining Quantity: {product['quantity']}")
        return subtotal
    except ValueError as error:
        print(f"Error: {error}")
        return None
#Function for displaying inventory
def display_inventory():
    print("\n*** Inventory Report ***")
    print("------------------------------------------")
    for product in products:
        print(f"SKU: {product['sku']}")
        print(f"Name: {product['name']}")
        print(f"Category: {product['category']}")
        print(f"Unit Price: ${product['unit_price']:.2f}")
        print(f"Quantity: {product['quantity']}")
        print(f"Active Status: {product['active_status']}")
        print("------------------------------------------")
#Function for displaying menu
def display_menu():
    print("\n*** Menu Actions ***")
    print("1. Add Product")
    print("2. Find Product by SKU")
    print("3. Restock Product")
    print("4. Sale Transaction")
    print("5. Inventory Report")
    print("6. Exit")
#Function for repeating command line menu
def main():
    while True:
        display_menu()
        choice = input("Enter your choice (1-6): ")
        if choice == "1":
            add_product()
        elif choice == "2":
            sku = input("Enter SKU to find: ")
            product = find_by_SKU(sku)
            if product is not None:
                print("\nProduct Found:")
                print(f"SKU: {product['sku']}")
                print(f"Name: {product['name']}")
                print(f"Category: {product['category']}")
                print(f"Unit Price: ${product['unit_price']:.2f}")
                print(f"Quantity: {product['quantity']}")
            else:
                print("Product not found")
        elif choice == "3":
            restock_product()
        elif choice == "4":
            record_sale()
        elif choice == "5":
            display_inventory()
        elif choice == "6":
            print("Exiting Program")
            break
        else:
            print("Invalid choice. Please try again.")
main()

#WEEK 7
#Store product information
products = [
    {
        "sku": "DRK001",
        "name": "Latte",
        "category": "Drink",
        "unit_price": 3.00,
        "quantity": 2,
        "low_stock_threshold": 3,
        "active_status": True
    },
    {
        "sku": "DRK002",
        "name": "Drip Coffee",
        "category": "Drink",
        "unit_price": 2.00,
        "quantity": 20,
        "low_stock_threshold": 5,
        "active_status": True
    },
    {
        "sku": "FD001",
        "name": "Blueberry Scone",
        "category": "Food",
        "unit_price": 3.00,
        "quantity": 8,
        "low_stock_threshold": 2,
        "active_status": True
    }
]
# Function for normalizing SKU
def normalize_sku(sku):
    return sku.strip().upper()

#Function for find by SKU
def find_by_SKU(sku):
    sku = normalize_sku(sku)
    for product in products:
        if product["sku"] == sku:
            return product
    return None

# Function for searching products by name
def search_products_by_name(search_text):
    search_text = search_text.strip().casefold()
    if search_text == "":
        print("Search cannot be empty.")
        return []
    results = []
    for product in products:
        if search_text in product["name"].casefold():
            results.append(product)
    return results

#Function for product validation
def validate_product(sku, name, category, price, quantity):
    if sku == "":
        raise ValueError("SKU cannot be empty")
    if find_by_SKU(sku) is not None:
        raise ValueError("Duplicate SKU")
    if name == "":
        raise ValueError("Product name cannot be empty")
    if category == "":
        raise ValueError("Category cannot be empty")
    if price <= 0:
        raise ValueError("Price must be positive")
    if quantity < 0:
        raise ValueError("Quantity cannot be negative")
    return True

#Function for quantity validation
def validate_quantity(quantity):
    if quantity <= 0:
        raise ValueError("Quantity must be positive")
    return True

#Function for adding product
def add_product():
    try:
        sku = normalize_sku(input("Enter new SKU: "))
        while find_by_SKU(sku) is not None:
            print("Error: Duplicate SKU. Please enter a unique SKU.")
            sku = normalize_sku(input("Enter new SKU: "))
        name = input("Enter product name: ").strip()
        category = input("Enter product category: ").strip()
        price = float(input("Enter unit price: $ "))
        quantity = int(input("Enter quantity: "))
        validate_product(sku, name, category, price, quantity)
        new_product = {
            "sku": sku,
            "name": name,
            "category": category,
            "unit_price": price,
            "quantity": quantity,
            "low_stock_threshold": 3,
            "active_status": True
        }
        products.append(new_product)
        print("Product successfully added!")
        return new_product
    except ValueError as error:
        print(f"Error: {error}")
        return None

#Function for restocking
def restock_product():
    try:
        sku = input("Enter SKU to restock: ")
        product = find_by_SKU(sku)
        if product is None:
            raise ValueError("Product not found")
        quantity_before = product["quantity"]
        amount = int(input("Enter restock quantity: "))
        if amount <= 0:
            raise ValueError("Restock quantity must be positive")
        product["quantity"] += amount
        quantity_after = product["quantity"]
        print(f"Quantity before restock: {quantity_before}")
        print(f"Quantity after restock: {quantity_after}")
        return quantity_before, quantity_after
    except ValueError as error:
        print(f"Error: {error}")
        return None

#Function for recording sale
def record_sale():
    try:
        sku = input("Enter SKU to sell: ")
        product = find_by_SKU(sku)
        if product is None:
            raise ValueError("Product not found")
        if not product["active_status"]:
            raise ValueError("Product is inactive")
        sell_quantity = int(input("Enter quantity to sell: "))
        validate_quantity(sell_quantity)
        if sell_quantity > product["quantity"]:
            raise ValueError("Sale exceeds available inventory")
        subtotal = product["unit_price"] * sell_quantity
        product["quantity"] -= sell_quantity
        print("\n*** Sales Receipt ***")
        print(f"Product: {product['name']}")
        print(f"Unit Price: ${product['unit_price']:.2f}")
        print(f"Quantity Sold: {sell_quantity}")
        print(f"Subtotal: ${subtotal:.2f}")
        print(f"Remaining Quantity: {product['quantity']}")
        return subtotal
    except ValueError as error:
        print(f"Error: {error}")
        return None

#Function for displaying inventory
def display_inventory():
    print("\n*** Inventory Report ***")
    print("------------------------------------------")
    for product in products:
        print(f"SKU: {product['sku']}")
        print(f"Name: {product['name']}")
        print(f"Category: {product['category']}")
        print(f"Unit Price: ${product['unit_price']:.2f}")
        print(f"Quantity: {product['quantity']}")
        print(f"Active Status: {product['active_status']}")
        print("------------------------------------------")

#Function for displaying menu
def display_menu():
    print("\n*** Menu Actions ***")
    print("1. Add Product")
    print("2. Find Product by SKU")
    print("3. Search Product by Name")
    print("4. Restock Product")
    print("5. Sale Transaction")
    print("6. Inventory Report")
    print("7. Exit")

#Function for repeating command line menu
def main():
    while True:
        display_menu()
        choice = input("Enter your choice (1-7): ").strip()
        if choice == "1":
            add_product()
        elif choice == "2":
            sku = input("Enter SKU to find: ").strip()
            product = find_by_SKU(sku)
            if product is not None:
                print("\n*** Product Found ***")
                print(f"SKU: {product['sku']}")
                print(f"Name: {product['name']}")
                print(f"Category: {product['category']}")
                print(f"Unit Price: ${product['unit_price']:.2f}")
                print(f"Quantity: {product['quantity']}")
            else:
                print("Product not found.")
        elif choice == "3":
            search_text = input("Enter product name or keyword: ")
            results = search_products_by_name(search_text)
            if results:
                print("\n Search Results: ")
                for product in results:
                    print("------------------------------------------")
                    print(f"SKU: {product['sku']}")
                    print(f"Name: {product['name']}")
                    print(f"Category: {product['category']}")
                    print(f"Unit Price: ${product['unit_price']:.2f}")
                    print(f"Quantity: {product['quantity']}")
                print("------------------------------------------")
            else:
                print("No matching products found.")
        elif choice == "4":
            restock_product()
        elif choice == "5":
            record_sale()
        elif choice == "6":
            display_inventory()
        elif choice == "7":
            print("Exiting Program.")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 7.")
main()

#WEEK 8
#Store product information in a dictionary
products = {
    "DRK001": {
        "sku": "DRK001",
        "name": "Latte",
        "category": "Drink",
        "unit_price": 3.00,
        "quantity": 2,
        "low_stock_threshold": 3,
        "active_status": True
    },
    "DRK002": {
        "sku": "DRK002",
        "name": "Drip Coffee",
        "category": "Drink",
        "unit_price": 2.00,
        "quantity": 20,
        "low_stock_threshold": 5,
        "active_status": True
    },
    "FD001": {
        "sku": "FD001",
        "name": "Blueberry Scone",
        "category": "Food",
        "unit_price": 3.00,
        "quantity": 8,
        "low_stock_threshold": 2,
        "active_status": True
    },
    "FD002": {
        "sku": "FD002",
        "name": "Cranberry Scone",
        "category": "Food",
        "unit_price": 3.00,
        "quantity": 4,
        "low_stock_threshold": 2,
        "active_status": True
    },
    "FD003": {
        "sku": "FD003",
        "name": "Bagel",
        "category": "Food",
        "unit_price": 3.50,
        "quantity": 12,
        "low_stock_threshold": 3,
        "active_status": True
    }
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
        if search_text in product["name"].casefold():
            results.append(product)
    return results

#Function for product validation
def validate_product(sku, name, category, price, quantity):
    if sku.strip() == "":
        raise ValueError("SKU cannot be empty")
    if find_by_SKU(sku) is not None:
        raise ValueError("Duplicate SKU")
    if name.strip() == "":
        raise ValueError("Product name cannot be empty")
    if category.strip() == "":
        raise ValueError("Category cannot be empty")
    if price <= 0:
        raise ValueError("Price must be positive")
    if quantity < 0:
        raise ValueError("Quantity cannot be negative")
    return True

#Function for quantity validation
def validate_quantity(quantity):
    if quantity <= 0:
        raise ValueError("Quantity must be positive")
    return True

#Function for adding product
def add_product():
    try:
        sku = normalize_sku(input("Enter new SKU: "))
        while find_by_SKU(sku) is not None:
            print("Error: Duplicate SKU. Please enter a unique SKU.")
            sku = normalize_sku(input("Enter new SKU: "))
        name = input("Enter product name: ").strip()
        category = input("Enter product category: ").strip()
        price = float(input("Enter unit price: $ "))
        quantity = int(input("Enter quantity: "))
        validate_product(sku, name, category, price, quantity)
        new_product = {
            "sku": sku,
            "name": name,
            "category": category,
            "unit_price": price,
            "quantity": quantity,
            "low_stock_threshold": 3,
            "active_status": True
        }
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
        quantity_before = product["quantity"]
        amount = int(input("Enter restock quantity: "))
        if amount <= 0:
            raise ValueError("Restock quantity must be positive")
        product["quantity"] += amount
        quantity_after = product["quantity"]
        print(f"Quantity before restock: {quantity_before}")
        print(f"Quantity after restock: {quantity_after}")
        return quantity_before, quantity_after
    except ValueError as error:
        print(f"Error: {error}")
        return None

#Function for recording sale
def record_sale():
    try:
        sku = input("Enter SKU to sell: ")
        product = find_by_SKU(sku)
        if product is None:
            raise ValueError("Product not found")
        if not product["active_status"]:
            raise ValueError("Product is inactive")
        sell_quantity = int(input("Enter quantity to sell: "))
        validate_quantity(sell_quantity)
        if sell_quantity > product["quantity"]:
            raise ValueError("Sale exceeds available inventory")
        #Get and validate transaction date before updating inventory
        sale_date = input(
            "Enter transaction date and time "
            "(YYYY-MM-DD HH:MM:SS): "
        ).strip()
        from datetime import datetime
        try:
            datetime.strptime(sale_date, "%Y-%m-%d %H:%M:%S")
        except ValueError:
            raise ValueError(
                "Invalid date. Use YYYY-MM-DD HH:MM:SS."
            )
        subtotal = product["unit_price"] * sell_quantity
        product["quantity"] -= sell_quantity
        #Create sales transaction
        transaction_number = len(sales_history) + 1
        transaction_id = "TXN" + str(transaction_number)
        transaction = {
            "transaction_id": transaction_id,
            "sku": product["sku"],
            "product_name": product["name"],
            "unit_price": product["unit_price"],
            "quantity_sold": sell_quantity,
            "subtotal": subtotal,
            "date": sale_date
        }
        #Add transaction to sales history
        sales_history.append(transaction)
        print("\n*** Sales Receipt ***")
        print(f"Transaction ID: {transaction_id}")
        print(f"Product: {product['name']}")
        print(f"Unit Price: ${product['unit_price']:.2f}")
        print(f"Quantity Sold: {sell_quantity}")
        print(f"Subtotal: ${subtotal:.2f}")
        print(f"Remaining Quantity: {product['quantity']}")
        return subtotal
    except ValueError as error:
        print(f"Error: {error}")
        return None

#Function for displaying complete inventory report
def display_inventory():
    print("\n*** Inventory Report ***")
    print("------------------------------------------")
    for product in products.values():
        print(f"SKU: {product['sku']}")
        print(f"Name: {product['name']}")
        print(f"Category: {product['category']}")
        print(f"Unit Price: ${product['unit_price']:.2f}")
        print(f"Quantity: {product['quantity']}")
        print(
            f"Low Stock Threshold: "
            f"{product['low_stock_threshold']}"
        )
        print(f"Active Status: {product['active_status']}")
        print("------------------------------------------")
    total_products = len(products)
    total_units = 0
    inventory_value = 0
    for product in products.values():
        total_units += product["quantity"]
        inventory_value += (
            product["unit_price"] * product["quantity"]
        )
    print(f"Total Products: {total_products}")
    print(f"Total Units: {total_units}")
    print(f"Total Inventory Value: ${inventory_value:.2f}")

#Function for displaying low-stock report
def display_low_stock_report():
    print("\n*** Low Stock Report ***")
    print("------------------------------------------")
    low_stock_count = 0
    for product in products.values():
        if product["quantity"] <= product["low_stock_threshold"]:
            print(f"SKU: {product['sku']}")
            print(f"Name: {product['name']}")
            print(f"Quantity: {product['quantity']}")
            print(
                f"Low Stock Threshold: "
                f"{product['low_stock_threshold']}"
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
        if new_price != "":
            price = float(new_price)
            if price <= 0:
                raise ValueError("Price must be positive.")
        if new_quantity != "":
            quantity = int(new_quantity)
            if quantity < 0:
                raise ValueError("Quantity cannot be negative.")
        if new_threshold != "":
            threshold = int(new_threshold)
            if threshold < 0:
                raise ValueError("Threshold cannot be negative.")
        if new_status not in ["", "yes", "no"]:
            raise ValueError("Please enter yes or no.")
        #Apply changes after all entries are validated
        if new_name != "":
            product["name"] = new_name
        if new_category != "":
            product["category"] = new_category
        if new_price != "":
            product["unit_price"] = price
        if new_quantity != "":
            product["quantity"] = quantity
        if new_threshold != "":
            product["low_stock_threshold"] = threshold
        if new_status == "yes":
            product["active_status"] = True
        elif new_status == "no":
            product["active_status"] = False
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
                for key, value in product.items():
                    print(f"{key}: {value}")
            else:
                print("Product not found.")
        elif choice == "3":
            search_text = input("Enter product name or keyword: ")
            results = search_products_by_name(search_text)
            if results:
                print("\n*** Search Results ***")
                for product in results:
                    print("------------------------------------------")
                    print(f"SKU: {product['sku']}")
                    print(f"Name: {product['name']}")
                    print(f"Category: {product['category']}")
                    print(f"Unit Price: ${product['unit_price']:.2f}")
                    print(f"Quantity: {product['quantity']}")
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
main()


#WEEK 9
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
        price = float(input("Enter unit price: $ "))
        quantity = int(input("Enter quantity: "))
        low_stock_threshold = int(input("Enter low-stock threshold: "))
        active_input = input("Is the product active? (yes/no): ").strip().casefold()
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
        amount = int(input("Enter restock quantity: "))
        #Use Product class method to restock
        product.restock(amount)
        quantity_after = product.quantity
        print(f"Quantity before restock: {quantity_before}")
        print(f"Quantity after restock: {quantity_after}")
        return quantity_before, quantity_after
    except ValueError as error:
        print(f"Error: {error}")
        return None

#Function for recording sale
def record_sale():
    try:
        sku = input("Enter SKU to sell: ")
        product = find_by_SKU(sku)
        if product is None:
            raise ValueError("Product not found")
        sell_quantity = int(input("Enter quantity to sell: "))
        #Calculate subtotal before changing inventory
        subtotal = product.unit_price * sell_quantity
        #Get and validate transaction date
        sale_date = input(
            "Enter transaction date and time "
            "(YYYY-MM-DD HH:MM:SS): "
        ).strip()
        from datetime import datetime
        try:
            datetime.strptime(sale_date, "%Y-%m-%d %H:%M:%S")
        except ValueError:
            raise ValueError(
                "Invalid date. Use YYYY-MM-DD HH:MM:SS."
            )
        #Use Product class method to record sale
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
        print("\n*** Sales Receipt ***")
        print(f"Transaction ID: {transaction_id}")
        print(f"Product: {product.name}")
        print(f"Unit Price: ${product.unit_price:.2f}")
        print(f"Quantity Sold: {sell_quantity}")
        print(f"Subtotal: ${subtotal:.2f}")
        print(f"Remaining Quantity: {product.quantity}")
        return subtotal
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
        if new_name != "" and new_name.strip() == "":
            raise ValueError("Product name cannot be empty")
        if new_category != "" and new_category.strip() == "":
            raise ValueError("Category cannot be empty")
        if new_price != "":
            price = float(new_price)
            if price <= 0:
                raise ValueError("Price must be positive.")
        if new_quantity != "":
            quantity = int(new_quantity)
            if quantity < 0:
                raise ValueError("Quantity cannot be negative.")
        if new_threshold != "":
            threshold = int(new_threshold)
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
main()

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
