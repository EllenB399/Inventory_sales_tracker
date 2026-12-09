#Week15_test.py
#Week 15 tests for the coffee shop inventory system
from models import Product
from transactions import Sale
from inventory import process_sale
from reports import (
    calculate_total_quantity_sold,
    display_inventory,
    display_low_stock_report,
    display_sales_history,
    display_sales_summary,
    display_sales_by_product,
    display_sales_by_category,
    display_best_selling_product
)
from storage import (
    products,
    transactions,
    load_data,
    load_products,
    load_transactions,
    save_products,
    save_transactions
)
#Run test and display the result
def run_test(test_number, test_name, test_function):
    print("Test", test_number, "-", test_name)
    try:
        test_function()
        print("PASS")
    except (AssertionError, ValueError, TypeError, KeyError) as error:
        print("FAIL:", error)


#Load saved information before testing
print("*** WEEK 15 TEST SUITE ***")
load_data()

#Keep a copy of the original information
original_products = products.copy()
original_transactions = transactions.copy()

#Create a temporary product for testing
test_product = Product(
    "TEST001",
    "Test Coffee",
    "Drink",
    2.50,
    10,
    3,
    True
)

#Add the temporary product to the inventory
products["TEST001"] = test_product

#Test 1: Create a valid product
def test_valid_product():
    product = Product(
        "TEST002",
        "Test Latte",
        "Drink",
        3.00,
        5,
        2,
        True
    )
    assert product.sku == "TEST002"
    assert product.quantity == 5

#Test 2: Reject a product with a blank SKU
def test_blank_sku():
    try:
        Product("", "Test Coffee", "Drink", 2.50, 5, 2, True)
        assert False, "Blank SKU should be rejected"
    except ValueError:
        assert True

#Test 3: Reject a product with a negative quantity
def test_negative_product_quantity():
    try:
        Product("TEST003", "Test Coffee", "Drink", 2.50, -5, 2, True)
        assert False, "Negative quantity should be rejected"
    except ValueError:
        assert True

#Test 4: Check low-stock status
def test_low_stock():
    product = Product(
        "TEST004",
        "Test Scone",
        "Food",
        3.00,
        2,
        3,
        True
    )
    assert product.is_low_stock() == True

#Test 5: Process a normal sale
def test_normal_sale():
    sale = process_sale(
        "TEST001",
        2,
        "2026-12-09 15:00:00"
    )
    assert sale.quantity == 2
    assert sale.subtotal == 5.00
    assert test_product.quantity == 8

#Test 6: Reject a sale that exceeds available inventory
def test_overselling():
    original_quantity = test_product.quantity

    try:
        process_sale(
            "TEST001",
            20,
            "2026-12-09 15:01:00"
        )
        assert False, "Overselling should be rejected"
    except ValueError:
        assert test_product.quantity == original_quantity

#Test 7: Reject a sale of zero units
def test_zero_sale():
    try:
        process_sale(
            "TEST001",
            0,
            "2026-12-09 15:02:00"
        )
        assert False, "Zero quantity should be rejected"
    except ValueError:
        assert True

#Test 8: Reject a sale with a negative quantity
def test_negative_sale():
    try:
        process_sale(
            "TEST001",
            -2,
            "2026-12-09 15:03:00"
        )
        assert False, "Negative quantity should be rejected"
    except ValueError:
        assert True

#Test 9: Reject a sale of an inactive product
def test_inactive_product_sale():
    test_product.active_status = False
    try:
        process_sale(
            "TEST001",
            1,
            "2026-12-09 15:04:00"
        )
        assert False, "Inactive product sale should be rejected"
    except ValueError:
        assert test_product.quantity == 8
    finally:
        test_product.active_status = True

#Test 10: Check total sales revenue
def test_total_revenue():
    total_revenue = 0
    for transaction in transactions:
        if isinstance(transaction, Sale):
            total_revenue += transaction.subtotal
    assert total_revenue >= 5.00

#Test 11: Check total units sold
def test_total_units_sold():
    total_units = 0
    for transaction in transactions:
        if isinstance(transaction, Sale):
            total_units += transaction.quantity
    assert total_units >= 2

#Test 12: Compare recursive and standard quantity totals
def test_recursive_total():
    standard_total = 0
    for transaction in transactions:
        if isinstance(transaction, Sale):
            standard_total += transaction.quantity
    recursive_total = calculate_total_quantity_sold(transactions)
    assert standard_total == recursive_total

#Test 13: Check inventory report
def test_inventory_report():
    display_inventory()
    assert "TEST001" in products

#Test 14: Check low-stock report
def test_low_stock_report():
    display_low_stock_report()
    assert test_product.is_low_stock() == False

#Test 15: Check transaction history report
def test_transaction_history():
    display_sales_history()
    assert len(transactions) > 0

#Test 16: Check sales summary report
def test_sales_summary():
    display_sales_summary()
    assert calculate_total_quantity_sold(transactions) >= 2

#Test 17: Check sales by product report
def test_sales_by_product():
    display_sales_by_product()
    assert "TEST001" in products

#Test 18: Check sales by category report
def test_sales_by_category():
    display_sales_by_category()
    assert "TEST001" in products

#Test 19: Check best-selling product report
def test_best_selling_product():
    display_best_selling_product()
    assert calculate_total_quantity_sold(transactions) >= 2

#Test 20: Save and reload inventory and transactions
def test_save_and_reload():
    save_products()
    save_transactions()
    load_products()
    load_transactions()
    assert "TEST001" in products
    assert products["TEST001"].quantity == 8
    test_sale_found = False
    for transaction in transactions:
        if (transaction.sku == "TEST001"
                and isinstance(transaction, Sale)):
            test_sale_found = True
    assert test_sale_found == True

#Run all tests
try:
    run_test(1, "Create a valid product", test_valid_product)
    run_test(2, "Reject a blank SKU", test_blank_sku)
    run_test(3, "Reject a negative product quantity", test_negative_product_quantity)
    run_test(4, "Check low-stock status", test_low_stock)
    run_test(5, "Process a normal sale", test_normal_sale)
    run_test(6, "Reject overselling", test_overselling)
    run_test(7, "Reject a zero quantity sale", test_zero_sale)
    run_test(8, "Reject a negative quantity sale", test_negative_sale)
    run_test(9, "Reject a sale of an inactive product", test_inactive_product_sale)
    run_test(10, "Calculate total sales revenue", test_total_revenue)
    run_test(11, "Calculate total units sold", test_total_units_sold)
    run_test(12, "Compare recursive and standard totals", test_recursive_total)
    run_test(13, "Display inventory report", test_inventory_report)
    run_test(14, "Display low-stock report", test_low_stock_report)
    run_test(15, "Display transaction history", test_transaction_history)
    run_test(16, "Display sales summary", test_sales_summary)
    run_test(17, "Display sales by product", test_sales_by_product)
    run_test(18, "Display sales by category", test_sales_by_category)
    run_test(19, "Display best-selling product", test_best_selling_product)
    run_test(20, "Save and reload inventory and transactions", test_save_and_reload)

finally:
    #Restore the original inventory and transaction information
    products.clear()
    products.update(original_products)
    transactions.clear()
    transactions.extend(original_transactions)
    #Save the original information back to the JSON files
    save_products()
    save_transactions()

print("\n*** TESTING COMPLETE ***")
