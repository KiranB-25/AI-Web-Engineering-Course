"""This program emties the list using various 
list methods
"""
#create a list of items 

items = ["pen", "pencil", "eraser", "pen", "ruler", "sharpener"]
items.remove("pen")
print(items)   #first pen is removed 

#use pop(2) store the poped item and print it with the list
popped_item = items.pop(2)
print(popped_item)
print(items)

#pop() with no index print the popoed item and list
pop_item = items.pop()
print(pop_item)
print(items)

# del items[0]
del items[0]
print(items)

#use clear() to clear the elements of list
items.clear()
print(len(items))
