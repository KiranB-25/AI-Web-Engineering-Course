"""This program counts specific grades and find the index positions of C
 and B in a list.
"""

# create a grade list
grades = ["A", "B", "A", "C", "B", "A", "D"]

# count how many times A, B, and F appear in the list
count_a = grades.count("A")
count_b = grades.count("B")
count_f = grades.count("F")
print(count_a, count_b, count_f)

# find the index number of first C and first B
index_c = grades.index("C")
index_b = grades.index("B")
print(index_c, index_b)





