#Week11_Test_Suite.py
#Import the classes, inventory functions, and shared data
from models import Product
from inventory import (
    normalize_sku,
    find_by_SKU,
    search_products_by_name,
    process_sale
)
from storage import products, sales_history
from reports import (
    display_inventory,
    display_low_stock_report,
    display_sales_history
)
from main import display_menu

print("\n*** Inventory Management Test Results ***")

#Test 1: Normal product creation
product = Product(
    "TEST001",
    "Test Coffee",
    "Drink",
    3.00,
    10,
    3,
    True
)
assert product.quantity == 10
assert product.name == "Test Coffee"
print("Test 1 Passed: Product created successfully.")

#Test 2: Normal restocking
product.restock(5)
assert product.quantity == 15
print("Test 2 Passed: Product restocked successfully.")

#Test 3: Normal sale
product.sell(3)
assert product.quantity == 12
print("Test 3 Passed: Sale completed successfully.")

#Test 4: Low-stock boundary
product.quantity = 3
assert product.is_low_stock() == True
print("Test 4 Passed: Low-stock boundary identified.")

#Test 5: Product above low-stock threshold
product.quantity = 4
assert product.is_low_stock() == False
print("Test 5 Passed: Product above threshold identified.")

#Test 6: Empty SKU
try:
    Product(
        "",
        "Coffee",
        "Drink",
        3.00,
        10,
        3,
        True
    )
    assert False, "Empty SKU should not be accepted."
except ValueError:
    print("Test 6 Passed: Empty SKU rejected.")

#Test 7: Zero price
try:
    Product(
        "TEST002",
        "Coffee",
        "Drink",
        0,
        10,
        3,
        True
    )
    assert False, "Zero price should not be accepted."
except ValueError:
    print("Test 7 Passed: Zero price rejected.")

#Test 8: Negative inventory quantity
try:
    Product(
        "TEST003",
        "Coffee",
        "Drink",
        3.00,
        -1,
        3,
        True
    )
    assert False, "Negative quantity should not be accepted."
except ValueError:
    print("Test 8 Passed: Negative quantity rejected.")

#Test 9: Zero restocking quantity
try:
    product.restock(0)
    assert False, "Zero restocking should not be accepted."
except ValueError:
    print("Test 9 Passed: Zero restocking rejected.")

#Test 10: Overselling
original_quantity = product.quantity

try:
    product.sell(product.quantity + 1)
    assert False, "Overselling should not be accepted."
except ValueError:
    assert product.quantity == original_quantity
    print("Test 10 Passed: Overselling rejected without changing inventory.")

#Test 11: Inactive product sale
product.active_status = False

try:
    product.sell(1)
    assert False, "Inactive product should not be sold."
except ValueError:
    assert product.quantity == original_quantity
    print("Test 11 Passed: Inactive product sale rejected.")

#Test 12: SKU normalization
assert normalize_sku(" drk001 ") == "DRK001"
print("Test 12 Passed: SKU is normalized.")

#Test 13: Find product using a lowercase SKU
assert find_by_SKU("drk001") is not None
print("Test 13 Passed: Product found using a lowercase SKU.")

#Test 14: Search products by name
search_results = search_products_by_name("Latte")
assert len(search_results) > 0
print("Test 14 Passed: Product search by name completed.")

#Test 15: Search is not affected by capitalization
search_results = search_products_by_name("LATTE")
assert len(search_results) > 0
print("Test 15 Passed: Product search ignores capitalization.")

#Test 16: Overselling does not change inventory or sales history
test_product = products["DRK001"]
original_quantity = test_product.quantity
original_history = sales_history.copy()
try:
    process_sale(
        "DRK001",
        original_quantity + 1,
        "2026-12-05 10:00:00"
    )
    assert False, "Overselling should not be accepted."
except ValueError:
    assert test_product.quantity == original_quantity
    assert sales_history == original_history
    print(
        "Test 16 Passed: Overselling did not change "
        "inventory or sales history."
    )

#Test 17: Invalid transaction date
original_quantity = test_product.quantity
original_history = sales_history.copy()
try:
    process_sale(
        "DRK001",
        1,
        "invalid-date"
    )
    assert False, "Invalid date should not be accepted."
except ValueError:
    assert test_product.quantity == original_quantity
    assert sales_history == original_history
    print("Test 17 Passed: Invalid transaction date rejected.")

#Test 18: Report functions can be called
print("\nDisplaying inventory report:")
display_inventory()

print("\nDisplaying low-stock report:")
display_low_stock_report()

print("\nDisplaying sales history report:")
display_sales_history()

print("Test 18 Passed: Report functions ran successfully.")

#Test 19: Main menu can be displayed after importing main.py
print("\nDisplaying main menu:")
display_menu()

print("Test 19 Passed: Main menu displayed successfully.")

print("------------------------------------------")
print("All tests passed successfully!")
