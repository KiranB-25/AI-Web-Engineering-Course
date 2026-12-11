"""This program counts the number of votes and 
also uses the index() to find the first occurrence of an 
element in the tuple
"""

# create a votes tuple
votes = ("A", "B", "A", "C", "A", "B")

# count the number of votes for each candidate
count_A = votes.count("A")
count_B = votes.count("B")
count_C = votes.count("C")

print(f"Votes for A: {count_A}")
print(f"Votes for B: {count_B}")
print(f"Votes for C: {count_C}")

# find the first occurrence of c in the tuple
index_C = votes.index("C")

print(f"First occurrence of C: {index_C}")