
## 🏆 Exercise 2: Smart Inventory Manager
# This script manages an inventory system with features like adding items, updating stock, searching by category, and checking low stock.
def format_currency(value):
    return f"{value:,.2f}"

def print_inventory_value(inventory):
    total = sum(item['price'] * item['stock'] for item in inventory.values())
    print(f"\nCurrent Inventory Value: {format_currency(total)}")

def print_low_stock(inventory):
    low_stock = [name for name, item in inventory.items() if item['stock'] <= 5]
    if low_stock:
        print("\n LOW STOCK ALERT:")
        for name in low_stock:
            print(f"- {name} ({inventory[name]['stock']} units remaining)")

def add_item(inventory):
    name = input("Enter item name: ").strip()
    if name in inventory:
        print("Item already exists.")
        return
    try:
        price = float(input("Enter price: "))
        stock = int(input("Enter stock quantity: "))
        category = input("Enter category: ").strip()
        if price < 0 or stock < 0 or not category:
            raise ValueError
        inventory[name] = {"price": price, "stock": stock, "category": category}
        print(f"Added {name}.")
    except ValueError:
        print("Invalid input. Please enter valid price, stock, and category.")

def update_stock(inventory):
    name = input("Enter item name: ").strip()
    if name not in inventory:
        print("Item not found.")
        return
    try:
        change = int(input("Enter stock change (positive to add, negative to remove): "))
        if inventory[name]['stock'] + change < 0:
            print("Not enough stock to remove.")
            return
        inventory[name]['stock'] += change
        print(f"Updated stock for {name}: {inventory[name]['stock']}")
    except ValueError:
        print("Invalid input. Please enter an integer.")

def search_by_category(inventory):
    category = input("Category to search: ").strip()
    found = [(name, item) for name, item in inventory.items() if item['category'].lower() == category.lower()]
    if found:
        print(f"Found {len(found)} items in {category}:")
        for name, item in found:
            print(f"• {name} - {format_currency(item['price'])} ({item['stock']} in stock)")
    else:
        print(f"No items found in {category}.")

def check_low_stock(inventory):
    low_stock = [(name, item) for name, item in inventory.items() if item['stock'] <= 5]
    if low_stock:
        print("Low stock items:")
        for name, item in low_stock:
            print(f"- {name} ({item['stock']} units remaining)")
    else:
        print("No low stock items.")

def calculate_total_value(inventory):
    try:
        total = sum(item['price'] * item['stock'] for item in inventory.values())
        print(f"Total inventory value: {format_currency(total)}")
    except (KeyError, TypeError, ValueError) as e:
        print(f"Error calculating inventory value: {e}")

def main():
    inventory = {
        "Laptop": {"price": 999.99, "stock": 2, "category": "Electronics"},
        "Phone": {"price": 599.99, "stock": 15, "category": "Electronics"},
        "Desk": {"price": 199.99, "stock": 7, "category": "Furniture"},
        "Chair": {"price": 89.99, "stock": 10, "category": "Furniture"},
        "Notebook": {"price": 2.99, "stock": 50, "category": "Stationery"},
        "Pen": {"price": 1.49, "stock": 100, "category": "Stationery"}
    }
    menu = """
=== SMART INVENTORY MANAGER ===
1. Add new item
2. Update stock (add/remove)
3. Search items by category
4. Check low stock items (≤5 units)
5. Calculate total inventory value
6. Exit
"""
    while True:
        print(menu)
        print_inventory_value(inventory)
        print_low_stock(inventory)
        try:
            choice = int(input("\nChoose option: "))
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue
        if choice == 1:
            add_item(inventory)
            break
        elif choice == 2:
            update_stock(inventory)
            break
        elif choice == 3:
            search_by_category(inventory)
            break
        elif choice == 4:
            check_low_stock(inventory)
            break
        elif choice == 5:
            calculate_total_value(inventory)
            break
        elif choice == 6:
            print("Exiting. Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1-6.")

if __name__ == "__main__":
    main()
