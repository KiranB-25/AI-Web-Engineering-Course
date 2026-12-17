"""This perform shopping cart actions.
"""

cart = {}

while True:
    print("\n1. Add item")
    print("2. View cart")
    print("3. Checkout")
    choice = input("Choose an option (1-3): ")

    if choice == "1":
        name = input("Enter item name: ")
        price = float(input("Enter item price (Rs): "))
        cart[name] = price
        print(f"{name} added to cart.")

    elif choice == "2":
        if not cart:
            print("Your cart is empty.")
        else:
            for item, price in cart.items():
                print(f"- {item}: Rs {price}")
            print(f"Total: Rs {sum(cart.values())}")

    elif choice == "3":
        total = sum(cart.values())
        if total > 5000:
            discount = total * 0.10
            total = total - discount
            print(f"10% discount applied! You saved Rs {discount}")
        print(f"Final Total: Rs {total}")
        break

    else:
        print("Invalid choice. Please enter 1, 2, or 3.")

