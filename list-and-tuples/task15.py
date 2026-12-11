"""This program performs join, multiply, count items, and
find index positions in tuples.
"""

# create two tuples
t1 = ("a", "b")
t2 = (1, 2, 3)

# join, multiply, and find length
joined = t1 + t2
multiplied = t1 * 3
print(joined, multiplied, len(multiplied))

# count and find index in scores tuple
scores = (5, 8, 5, 9, 5, 7, 8)
print(scores.count(5), scores.count(8), scores.index(9), scores.index(8))
