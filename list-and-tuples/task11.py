"""This program performs indexing, slicing, and checking
membership on a tuple of days.
"""

# create a list of days
days = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")

# print length and data type
print(len(days), type(days))

# print first and last item
print(days[0], days[-1])

# slice Tuesday to Friday
print(days[1:5])

# slice weekend using negative index
print(days[-2:])

# slice first three days
print(days[0:3])

# check if Sat and Holiday are in the tuple
print("Sat" in days, "Holiday" in days)
