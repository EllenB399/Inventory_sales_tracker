# Inventory and Sales Tracker

### Ellen Buckingham, COSC 240

This project is a command-line Python application for a small store. 

A user will be able to manage products, restock inventory, record sales, prevent invalid transactions, save and reload data, and view useful reports.

### **_Store Scenario:_**

For my project, the store will be a small coffee shop that sells various beverages and bakery items. Some of the menu items are drip coffee, lattes, sparkling refreshers, bagels, and scones. 

### **_Individual Work Plan:_**

I will work on this project through the semester, building my Python application in incremental steps, running tests and making meaningful commits as I go.

### **_Expected Actions:_**

Once completed, the application is expected to add products, find products using SKU, restock products, record shop sales, and display the shop's inventory information. The application will also prevent invalid actions such as duplicate SKUs, negative inventory, invalid prices, and sales exceeding the available quantity.

### **_Definition of Done:_**

My project will be considered done when it includes all required tests and my application can perform the expected actions without any problems.

### **_Weekly Progress:_**

_**Week 2**_ — This week, I created the repository with the scr, tests, and data folders. I created a .gitignore and README.md with a project charter. I also created prototype.py. In prototype.py, I stored one product name, price, and quantity and and calculated a subtotal. _**Acceptance Check**_: The repository can be successfully accessed and the prototype run by every member.

---

_**Week 3**_ – This week, I defined the product fields: SKU, name, category, unit price, quantity, low-stock threshold, and active status. I created three synthetic product records for "Latte", "Drip Coffee", and "Blueberry Scone". Expected Inventory Line for Latte: "DRK001 | Latte | $3.00 | Qty: 2". Expected sales receipt line for Latte: "Subtotal: $3.00 x 2 = $6.00". State Trace for one sale and restock: "The initial inventory was 2 lattes. After restocking 5 lattes, the quantity increased to 7. Then, 2 lattes were then sold, leaving 5 lattes in stock." _**Acceptance Check**_: The prototype for this week calculates subtotal and remaining quantity correctly.

---

_**Week 4**_- This week, I added multiple validations to my prototype and saved a test file to my tests folder. I implemented validations for nonempty SKU/name/category, positive price, nonnegative inventory, and positive transaction quantity. I rejected duplicate SKU and sales exceeding available product quantity. I ensured the rejection actions left product information unchanged. _**Acceptance Check**_: I performed and recorded tests for a valid sale, duplicate SKU, blank name, and oversell attempt. I saved the test file to my test folder.

---

_**Week 5**_- This week, I wrote the following pseudocode for various workflows: 

***Add Product:***

Validate that new SKU is not a duplicate, no product information is left empty, price is positive, quantity is nonnegative. Raise ValueError if any of the validation requirements are not met. After validation, store the new product’s information.
Can be broken up into functions like validate_product(), find_by_SKU(), add_product()

***Restock a Product:***

Validate that restock quantity is not negative. Identify the correct product being restocked. Add the restock quantity to the existing product quantity. Return the quantity before and after restocking.
Broken up into functions like find_by_SKU(), validate_quantity(), restock_product()

***Record Sale:***

Identify the product being sold. Validate that the product exists and is active, that the amount being sold is a positive number, that the sale will not result in an oversale. After validation, calculate the subtotal for the sale. Subtract the amount sold from the product quantity. Display the sales receipt and return the subtotal.
Broken up into functions like find_by_SKU(), validate_quantity(), record_sale()

***Inventory report workflows:***

Retrieve products from the current inventory list. Display the SKU, name, category, price, quantity, and active status. Compare product quantities with their low-stock threshold. Display products that need restocked.
Broken up into functions like generate_report(), check_low_stock(), display_report()

**Testing Order**

1. Create and test find_by_SKU() to locate products using their SKU.
2. Create and test validate_product() and validate_quantity() to check product information and transaction quantities.
3. Create and test add_product() to add valid products and reject duplicates.
4. Create and test restock_product() to update inventory quantities.
5. Create and test record_sale() to process sales and prevent overselling.
6. Create and test check_low_stock() to identify products that need restocking.
7. Create and test generate_report() and display_report() to produce the inventory report.

In addition to the pseudocode for workflows, I also created the following menu mock-up:

***Menu Mock-Up***

The following menu will display when the program starts:

*** Menu ***
1. Add Product
2. Find Product by SKU
3. Restock Product
4. Sale Transaction
5. Inventory Report
6. Exit
   
Enter your choice (1-6):

---

_**Week 6**_ – This week, I updated the prototype with a repeating command-line menu. I implemented separate functions for displaying the menu, adding a product, finding by SKU, restocking, and recording a sale. Useful values are returned for each function. _**Acceptance Check**_: I successfully added a product, restocked it, sold some of it, viewed the final inventory, and exited the program. I recorded my tests and uploaded a test file to my tests folder.

---

_**Week 7**_– This week, I updated the repeating command-line menu to include normalized features as well as a product-name search. I normalized SKU, name, and category. I reviewed user prompts to make sure everything was readable. I made sure prices were displayed with two decimal places. I also completed the following tests:

**Test Log**

1) I tested the different features of the program to make sure they work correctly. When adding a product, I tested entering a new SKU and an existing SKU. The program successfully accepts unique SKUs and asks the user to enter another SKU if a duplicate is entered.

2) I tested SKU normalization by entering SKUs with lowercase letters and extra spaces. The program correctly recognizes them as the same SKU.

3) I tested searching with full product names and partial words. I also tested using uppercase and lowercase letters to make sure the search works regardless of capitalization.

4) I tested the validation features by entering empty product information, negative inventory quantities, zero or negative prices, and invalid sales quantities. The program correctly displays error messages when invalid information is entered.

5) I tested attempting to sell more products than are available in inventory. The program rejects the sale and does not change the product quantity.

6) I tested the inventory report and sales receipt to make sure product information is displayed clearly and prices use two decimal places.

All my tests passed successfully.

---

_**Week 8**_– This week, I updated my code from Week 7. The updated version stores products in a dictionary keyed by SKU. Sales are stored in a list of dictionaries. Reports were implemented for complete inventory, low-stock, and chronological sales-history. A product-update action was added, allowing changes to product fields without deleting past sales history. The menu display is also updated to display more options. _**Acceptance Check**_: I searched 5 products with SKU and Name searches and viewed their reports. I updated a product's information. I viewed the sales-history report. I completed a new sale and verified that the sales-history report displayed the new sale. I saved my written test notes to my test folder.

---

_**Week 9**_– This week, I updated my code by adding a Product class with attributes and methods that enforce the product business rules. 

Here is a simple UML diagram of the Product class:
## Product Class UML Diagram

```text
+-------------------------------+
|            Product            |
+-------------------------------+
| sku                           |
| name                          |
| category                      |
| unit_price                    |
| quantity                      |
| low_stock_threshold           |
| active_status                 |
+-------------------------------+
| __init__()                    |
| validate_quantity(quantity)   |
| restock(amount)               |
| sell(amount)                  |
| is_low_stock()                |
+-------------------------------+
```

_**Acceptance Check**_: I completed tests to show that a Product object successfully rejects an invalid quantity and properly reports low stock. I attempted to add a product with a negative quantity, which resulted in rejection of the product. I viewed inventory to make sure the product was not added. I then viewed the low stock report to make sure it worked properly. I saved a test file to my test folder.

---

_**Week 10**_– This week, I updated my code and added my code for Week 10 to my prototype.py. I created a test file with assertion scripts for 13 tests. I saved the test file to my test folder, along with a screenshot of its results. _**Acceptance Check**_: The tests ran successfully. Here are my written test notes: 

Test 1: Show that a Product object is created successfully. Input: Create a product with valid information and a quantity of 10. Expected results: Product object is created with the correct name and quantity. Actual results: Product object was created with the correct name and quantity. Pass/fail: Pass.

Test 2: Show that a product can be restocked. Input: Restock a product with 5 additional units when it has 10. Expected results: Product quantity increases to 15. Actual results: Product quantity increased to 15. Pass/fail: Pass.

Test 3: Show that a product can be sold. Input: Sell 3 units from a product with 15 in stock. Expected results: Product quantity decreases to 12. Actual results: Product quantity decreased to 12. Pass/fail: Pass.

Test 4: Show that low stock is detected. Input: Set product quantity and low-stock threshold to 3. Expected results: Product is identified as low stock. Actual results: Product was identified as low stock. Pass/fail: Pass.

Test 5: Show that a product above its low-stock threshold is not reported as low stock. Input: Set product quantity to 4 and threshold to 3. Expected results: Product is not identified as low stock. Actual results: Product was not identified as low stock. Pass/fail: Pass.

Test 6: Show that a Product object rejects an empty SKU. Input: Create a product without a SKU. Expected results: A ValueError is raised and the product is not created. Actual results: A ValueError was raised and the product was not created. Pass/fail: Pass.

Test 7: Show that a Product object rejects a zero unit price. Input: Create a product with a unit price of 0. Expected results: A ValueError is raised and the product is not created. Actual results: A ValueError was raised and the product was not created. Pass/fail: Pass.

Test 8: Show that a Product object rejects a negative quantity. Input: Create a product with a quantity of -1. Expected results: A ValueError is raised and the product is not created. Actual results: A ValueError was raised and the product was not created. Pass/fail: Pass.

Test 9: Show that a product rejects a restock quantity of zero. Input: Restock a product with 0 units. Expected results: An error is raised and the product quantity remains unchanged. Actual results: An error was raised and the product quantity remained unchanged. Pass/fail: Pass.

Test 10: Show that a product rejects a sale larger than its available quantity. Input: Attempt to sell more units than the product has in stock. Expected results: A ValueError is raised and the product quantity remains unchanged. Actual results: A ValueError was raised and the product quantity remained unchanged. Pass/fail: Pass.

Test 11: Show that inactive products cannot be sold. Input: Attempt to sell an inactive product. Expected results: A ValueError is raised and the product quantity remains unchanged. Actual results: A ValueError was raised and the product quantity remained unchanged. Pass/fail: Pass.

Test 12: Show that an oversell does not change inventory or sales history. Input: Attempt to sell more units of DRK001 than are available. Expected results: The sale is rejected, and both product quantity and sales history remain unchanged. Actual results: The sale was rejected, and both product quantity and sales history remained unchanged. Pass/fail: Pass.

Test 13: Show that an invalid transaction date is rejected. Input: Attempt to record a sale using an invalid date. Expected results: A ValueError is raised, and product quantity and sales history remain unchanged. Actual results: A ValueError was raised, and product quantity and sales history remained unchanged. Pass/fail: Pass.

---

_**Week 11**_– This week, I separated my code into 5 modules: models.py contains my class Product, inventory.py contains functions related to inventory management, reports.py contains functions for displaying inventory, low-stock, and sales-history, storage.py contains stored product information and sales-transactions, main.py contains the menu display and main(). I created and ran a test suite which I saved to my tests folder. Tests were included for normal operations, invalid inputs, low-stock boundaries, overselling, and invalid transaction dates. Tests were also included for module integration, report functions, and the main menu. All tests passed successfully.

_**Week 12**_– This week, I saved products and sales to documented JSON files in data/. I updated my python modules accordingly. _**Acceptance Check**_: My program runs successfully. I saved a product and sale, exit, restart, and verify identical inventory and sales totals.

---

_**Week 13**_– This week, I created a new module called transactions.py. In this module, I created a Transaction class with Sale and Restock subclasses. I also updated my other modules to keep everything working well together. Both Sale and Restock transactions are stored with a transaction identifier, product information, quantity, timestamp, and relevant price/subtotal data. I implemented polymorphic behavior in my transaction-history report with transaction.display_details() displaying different results depending on whether the transaction is a Sale or Restock. _**Acceptance Check**_: I ran my updated system and made both a valid Restock and Sale transaction. After each, I displayed the transaction history to find that both were successfully added.

---

_**Week 14**_– This week, I added a small recursive helper in my reports.py module. I included comments for the base case and recursive case. Base Case: If the list is empty, it returns 0 and stops the recursion. Recursive Case: It checks the first transaction, adds its quantity if it is a Sale, then calls itself with the remaining transactions. With my updated system, I tested invalid data rows, blank inputs, negative quantities, and malformed JSON. Everything ran as expected. I also cleaned up any duplicate code and improved error messages. _**Acceptance Check**_: I verified that the recursive total matches the total produced by the standard report. I did this by including an assertion statement at the end of my reports.py. Upon displaying the transaction history, a message appeared stating that the recursive and standard totals matched.

---

_**Week 15**_– This week, I added updated my Menu system with reports for complete inventory, low-stock items, transaction history, sales summary, sales by product, sales by category, and best-selling product. For the best-selling product, I included a documented tie-rule in my reports.py: "Tie rule: display every product with the highest quantity sold." With the added reports, my Main Menu System now has 14 actions to choose from. _**Acceptance Check**_: After updating my modules, I demonstrated one normal sale, a rejected oversell, and save/reload behavior. I also created a Week15_Tests.py in my test folder. It uses a temporary product for testing. It runs 20 tests. Based on these tests, I recorded a written expected/actual results test log:

Test 1: Create a valid product. Input: Valid product details, quantity 10. Expected: Product created correctly. Actual: Product created correctly. Pass/fail: Pass.

Test 2: Reject blank SKU. Input: Empty SKU. Expected: ValueError. Actual: ValueError raised. Pass/fail: Pass.

Test 3: Reject negative inventory. Input: Quantity -5. Expected: ValueError. Actual: ValueError raised. Pass/fail: Pass.

Test 4: Check low-stock status. Input: Quantity 2, threshold 3. Expected: Low-stock status detected. Actual: Low-stock status detected. Pass/fail: Pass.

Test 5: Process a sale. Input: Sell 2 TEST001 units. Expected: Quantity decreases to 8. Actual: Quantity decreased to 8. Pass/fail: Pass.

Test 6: Reject overselling. Input: Sell 20 units when 8 are available. Expected: Sale rejected; quantity unchanged. Actual: Sale rejected; quantity unchanged. Pass/fail: Pass.

Test 7: Reject zero-quantity sale. Input: Quantity 0. Expected: ValueError. Actual: ValueError raised. Pass/fail: Pass.

Test 8: Reject negative-quantity sale. Input: Quantity -2. Expected: ValueError. Actual: ValueError raised. Pass/fail: Pass.

Test 9: Reject inactive-product sale. Input: Sell 1 inactive unit. Expected: Sale rejected. Actual: Sale rejected. Pass/fail: Pass.

Test 10: Calculate revenue. Input: Sale transactions. Expected: Correct revenue total. Actual: Revenue calculated. Pass/fail: Pass.

Test 11: Calculate units sold. Input: Sale quantities. Expected: Correct units total. Actual: Units calculated. Pass/fail: Pass.

Test 12: Compare quantity calculations. Input: Recursive and standard totals. Expected: Totals match. Actual: Totals matched. Pass/fail: Pass.

Test 13: Display inventory report. Input: Run inventory report. Expected: Inventory details and totals displayed. Actual: Report displayed. Pass/fail: Pass.

Test 14: Display low-stock report. Input: Run low-stock report. Expected: Low-stock products displayed. Actual: Report displayed. Pass/fail: Pass.

Test 15: Display transaction history. Input: Run history report. Expected: Sales and restocks displayed. Actual: Report displayed. Pass/fail: Pass.

Test 16: Display sales summary. Input: Run sales summary. Expected: Revenue and units displayed. Actual: Report displayed. Pass/fail: Pass.

Test 17: Display sales by product. Input: Run product sales report. Expected: Sales grouped by product. Actual: Report displayed correctly. Pass/fail: Pass.

Test 18: Display sales by category. Input: Run category sales report. Expected: Sales grouped by category. Actual: Report displayed correctly. Pass/fail: Pass.

Test 19: Display best-selling product. Input: Run best-seller report. Expected: Highest-selling product(s) displayed, including ties. Actual: Report displayed correctly. Pass/fail: Pass.

Test 20: Save and reload data. Input: Save and reload inventory and transactions. Expected: TEST001 and its sale are preserved. Actual: Data reloaded correctly. Pass/fail: Pass.

---

***Week 16*** – This week, I completed final integration testing using GitHub Codespaces. I opened my repository in a clean cloud-based environment, verified that Python was available, and successfully launched my application using python src/main.py. I used Week15_Tests.py as my final test suite. I also ran the test suite using PYTHONPATH=src python tests/Week15_Tests.py. All tests ran successfully. These are the steps I used: 1. Open the project in GitHub Codespaces or a Python environment. 2. Open a terminal in the project folder. 3. Run the application:

```bash
python src/main.py
```

Run the test suite with:

```bash
PYTHONPATH=src python tests/Week15_Tests.py
```

The final test suite uses a temporary product to avoid changing the original inventory during testing.

***Acceptance Check***: The application launched successfully, and the final test suite completed without errors in the clean environment.

---
