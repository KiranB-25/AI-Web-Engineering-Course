"""This program manages store stock and
rates together using list and tuple sorting.
"""

# craete a list and a tuple
stock = ["rice", "sugar", "flour"]
rates = (180, 160, 120)

# 1. Add oil to list and 550 to tuple, then comparing lengths
stock.append("oil")
rates += (550,)
print(stock, rates)
print(len(stock) == len(rates))

# 2. Sort a list copy of rates to get highest and lowest without changing original tuple
rates_list = list(rates)
rates_list.sort()
print(rates_list[-1], rates_list[0])

# 3. Print sorted copy of stock without changing the original stock list
sorted_stock = sorted(stock)
print(sorted_stock, stock)
