"""This program performs the different list methods
on shopping list
"""
#create shopping list
shopping_list = ["bread", "milk", "eggs"]

#add rice at the end of list
shopping_list.append("rice")
print(shopping_list)

#add sugar at index 1
shopping_list.insert(1, "sugar")
print(shopping_list)

#remove milk from list
shopping_list.remove("milk")
print(shopping_list)

#pop last item from list and print it
last_item = shopping_list.pop()
print("Last item removed:", last_item)
