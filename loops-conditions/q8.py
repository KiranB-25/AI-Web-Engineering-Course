"""This program checks the occurance frequency of a number 
stores that value in dictionary
"""

nums = [3, 5, 3, 8, 5, 3, 9]
counts = {}

# 1. Count how many times each number appears
for num in nums:
    if num in counts:
        counts[num] += 1
    else:
        counts[num] = 1

# 2. Get the unique numbers from the dictionary keys
unique_nums = list(counts.keys())

# 3. Find the number with the highest count
most_frequent = None
max_count = 0

for num, count in counts.items():
    if count > max_count:
        max_count = count
        most_frequent = num

print(f"unique {unique_nums} · most frequent {most_frequent} ({max_count} times)")
