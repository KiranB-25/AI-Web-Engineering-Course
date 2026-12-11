"""This program performs the list comprehension to create
two lists of even and odd numbers from 1 to 15
"""
#create list of even numbers using list comprehension
even_nums = [num for num in range(1, 16) if num%2 == 0]
#print the list of even numbers
print(even_nums)

#create list of odd numbers using list comprehension
odd_nums = [num for num in range(1, 16) if num%2 != 0]
#print the list of odd numbers
print(odd_nums)