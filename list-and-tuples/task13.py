"""This program modifies a tuple by converting it to a list and back,
and add items with +=.
"""

# create a price tuple
prices = (250, 400, 150)

# 1. Trying to change tuple directly gives this error:
# TypeError: 'tuple' object does not support item assignment

# 2. Changing first price by converting tuple to list and back to tuple
temp_list = list(prices)
temp_list[0] = 300
prices = tuple(temp_list)
print(prices)

# 3. Add 500 using += and a one-item tuple
prices += (500,)
print(prices)

# 4. Remove 400 using list workaround
temp_list2 = list(prices)
temp_list2.remove(400)
prices = tuple(temp_list2)
print(prices)
