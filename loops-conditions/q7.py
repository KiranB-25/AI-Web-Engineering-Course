"""This program checks the product stock from list of tuples
"""

#create a list of tuples of products
products = [("Laptop", 150000, 3),
            ("Mouse", 2500, 0),
            ("Keyboard", 5000, 12),
            ("Monitor", 45000, 2)]

total_value = 0

for name, price, qty in products:
    total_value += price * qty

    if qty == 0:
        print(f"out of Stock: {name}")
    elif 1 <= qty <= 4:
        print(f"Low Stock: {name}")

#print total stock value
print(f"Total Stock Value : {total_value}")
