"""This program describe concept of many values , one value
and unpacking of multiple values.
"""
# assign many values to multiple variables
x, y, z = "Lahore", "Karachi", "Quetta"

#assign single value to multiple variables
a = b = c =  0

#unpack the list values
cities = ["Peshawar", "Multan", "Sialkot"]
d, e, f  = cities # unpack list values by assigning multiple variables

#print all the unpack values
print(x, y, z, "." , a, b, c, "." , d, e, f)
