# Shopping Cart System CLI App

cart = []

def add_item():
    name = input("Enter item name: ")
    try:
        price = float(input("Enter price: ₹"))
        quantity = int(input("Enter quantity: "))
        cart.append({"name": name, "price": price, "quantity": quantity})
        print(f"{quantity} x {name} added to cart.\n")
    except ValueError:
        print("Invalid input. Price must be a number and quantity must be an integer.\n")

def view_cart():
    if not cart:
        print("Cart is empty.\n")
        return
    print("\nItems in Cart:")
    print("{:<5} {:<15} {:<10} {:<10}".format("No.", "Item", "Price", "Quantity"))
    for i, item in enumerate(cart, start=1):
        print("{:<5} {:<15} ₹{:<10} {:<10}".format(i, item['name'], item['price'], item['quantity']))
    print()

def remove_item():
    view_cart()
    try:
        item_no = int(input("Enter item number to remove: "))
        if 1 <= item_no <= len(cart):
            removed = cart.pop(item_no - 1)
            print(f"{removed['name']} removed from cart.\n")
        else:
            print("Invalid item number.\n")
    except ValueError:
        print("Please enter a valid number.\n")

def view_total():
    if not cart:
        print("Cart is empty.\n")
        return
    total = sum(item['price'] * item['quantity'] for item in cart)
    print(f"Total Amount: ₹{total:.2f}\n")

def clear_cart():
    cart.clear()
    print("Cart cleared.\n")

def main():
    print("🛍️ Welcome to the Shopping Cart System 🛍️\n")
    while True:
        print("1. Add Item")
        print("2. View Cart")
        print("3. Remove Item")
        print("4. View Total")
        print("5. Clear Cart")
        print("6. Exit\n")

        choice = input("Choose an option (1-6): ")

        if choice == '1':
            add_item()
        elif choice == '2':
            view_cart()
        elif choice == '3':
            remove_item()
        elif choice == '4':
            view_total()
        elif choice == '5':
            clear_cart()
        elif choice == '6':
            print("Thank you for shopping!\n")
            break
        else:
            print("Invalid choice. Try again.\n")

main()
