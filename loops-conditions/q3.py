"""This program finds the highest
and lowest marks
"""

#create a price list
prices = [450, 1200, 300, 980, 75]

#select a price to compare other values 
highest_price = prices[0]

#loop through each price
for price in prices:
    if price > highest_price:
        highest_price = price

#print highest price
print(highest_price)


#2- find lowest price

prices = [450, 1200, 300, 980, 75]
lowest_price = prices[0]

for price in prices:
    if price < lowest_price:
        lowest_price = price

print(lowest_price)