#main.py
#Main menu system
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
    display_sales_history,
    display_sales_summary,
    display_sales_by_product,
    display_sales_by_category,
    display_best_selling_product
)
from storage import load_data

#Main menu function
def main():
    #Load saved information before displaying the menu
    load_data()

    while True:
        print("\n================================")
        print("MAIN MENU SYSTEM")
        print("================================")
        print("1. Add Product")
        print("2. Find Product by SKU")
        print("3. Search Products by Name")
        print("4. Restock Product")
        print("5. Record Sale")
        print("6. Update Product")
        print("7. Display Inventory Report")
        print("8. Display Low-Stock Report")
        print("9. Display Transaction History")
        print("10. Display Sales Summary")
        print("11. Display Sales by Product")
        print("12. Display Sales by Category")
        print("13. Display Best-Selling Product")
        print("14. Exit")

        choice = input("Enter your choice: ").strip()
        if choice == "1":
            add_product()
        elif choice == "2":
            sku = input("Enter SKU to find: ").strip()
            if sku == "":
                print("SKU cannot be blank.")
                continue
            product = find_by_SKU(sku)
            if product is None:
                print("Product not found.")
            else:
                print("\nProduct Found")
                print("SKU:", product.sku)
                print("Name:", product.name)
                print("Category:", product.category)
                print(f"Unit Price: ${product.unit_price:.2f}")
                print("Quantity:", product.quantity)
                print("Active:", product.active_status)
        elif choice == "3":
            search_text = input(
                "Enter product name to search: "
            ).strip()
            if search_text == "":
                print("Search text cannot be blank.")
                continue
            matching_products = search_products_by_name(search_text)
            if not matching_products:
                print("No matching products found.")
            else:
                print("\nMatching Products:")
                for product in matching_products:
                    print(
                        product.sku,
                        "-",
                        product.name,
                        "- Quantity:",
                        product.quantity
                    )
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
            display_sales_summary()
        elif choice == "11":
            display_sales_by_product()
        elif choice == "12":
            display_sales_by_category()
        elif choice == "13":
            display_best_selling_product()
        elif choice == "14":
            print("Exiting System")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 14.")

#Run the main menu
if __name__ == "__main__":
    main()
