"""This program removes the duplicate elements from the list
"""
nums = [3, 1, 3, 2, 1, 5]
unique_nums = []

for num in nums:
    if num not in unique_nums:
        unique_nums.append(num)

print(unique_nums)

