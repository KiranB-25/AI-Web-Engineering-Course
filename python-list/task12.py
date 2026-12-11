"""This program print the table of 7
using the list comprehension
"""
#print the table of 7 using list comprehension
table = [7 * i for i in range(1, 11)]
for num in table:
    print(num)