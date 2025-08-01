# 🏆 Exercise 2: Smart Inventory Manager
 **Time: 25 minutes**

### 📂 Setup
Create folder `exercise_2/` with file `inventory_manager.py`

### 🎯 Challenge
Manage a store inventory with stock tracking and low-stock alerts.

### 📋 Requirements
1. Use nested dictionary: `{"item_name": {"price": float, "stock": int, "category": str}}`
2. Menu options:
   - Add new item
   - Update stock (add/remove)
   - Search items by category
   - Check low stock items (≤5 units)
   - Calculate total inventory value
   - Exit
3. Format currency properly ($XX.XX)
4. Handle invalid inputs gracefully

Step 1: Defining the format_currency function:
- This function formats a value as currency with two decimal places and commas for thousands.

Step 2: Defining the print_inventory_value function:
- This function calculates the total value of the inventory by summing the product of price and stock for each item.
- It uses the format_currency function to format the total value.

Step 3: Defining the print_low_stock function:
- This function identifies items with low stock (5 or fewer units) and prints a low stock alert.

Step 4: Defining the add_item function:
- This function adds a new item to the inventory.
- It prompts the user to enter the item name, price, stock quantity, and category.
- It checks if the item already exists and if the input is valid.

Step 5: Defining the update_stock function:
- This function updates the stock quantity of an existing item.
- It prompts the user to enter the item name and the stock change.
- It checks if the item exists and if the stock change is valid.

Step 6: Defining the search_by_category function:
- This function searches for items by category.
- It prompts the user to enter a category and displays the items that match the category.

Step 7: Defining the check_low_stock function:    
- This function checks for low stock items and displays them.

Step 8: Defining the calculate_total_value function:
- This function calculates the total value of the inventory.

















