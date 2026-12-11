"""This program swaps the first and
last items of a list using star unpacking and +.
"""

# create a list of numbers 
nums = [10, 20, 30, 40, 50]

# unpack first item, middle items, and last item
first, *middle, last = nums

print(first, middle, last)

# join them back in swapped order using +
swapped = [last] + middle + [first]
print(swapped)
