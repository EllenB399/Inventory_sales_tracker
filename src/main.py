#main.py

from inventory import (
    add_product,
    find_by_SKU,
    search_products_by_name,
    restock_product,
    record_sale,
    update_product
)

from reports import (
    display_inventory,
    display_low_stock_report,
    display_sales_history
)

from storage import load_data


# Function for displaying menu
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


# Function for repeating command line menu
def main():

    # Load saved information before displaying the menu
    print("\nLoading inventory information...")
    load_data()

    print("Inventory Management System Ready.")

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


# Start program only when this file is run directly
if __name__ == "__main__":
    main()
