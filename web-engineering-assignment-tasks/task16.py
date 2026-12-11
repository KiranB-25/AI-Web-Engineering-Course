"""This program deals with shop bill challenge
"""

price = "1250.50"
qty = "3"

#convert the type
converted_price = float(price)
converted_qty   = int(qty)

#subtotal bill
subtotal = converted_price * converted_qty
total    = subtotal * 1.10  # adding 10%

#print results
print("Subtotal : ", subtotal)
print("Total amount: ", round(total,2))
print("Rounded", round(total))

