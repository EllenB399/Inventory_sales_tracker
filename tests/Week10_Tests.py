
#Import Product class and inventory information
from Week10 import Product, products, sales_history, process_sale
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

#Test 12: Overselling does not change inventory or sales history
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
        "Test 12 Passed: Overselling did not change "
        "inventory or sales history."
    )

#Test 13: Invalid transaction date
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
    print("Additional Test Passed: Invalid transaction date rejected.")

print("------------------------------------------")
print("All tests passed successfully!")
