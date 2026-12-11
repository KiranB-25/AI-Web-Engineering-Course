# sort the list

numbers = [42, 7, 19, 88, 3, 56]
numbers.sort()
print(numbers)

numbers.sort(reverse=True)
print(numbers)

names = ["Zara", "Ali", "bilal", "Hina"]
names.sort()
print(names)

names.sort(key=str.lower)
print(names)

names.reverse()
print(names)