"""This program shows the difference between copying a list 
and creating a reference to it.
"""

# create an original list
original = [10, 20, 30]

# make a reference and three separate copies
ref = original
c1 = original.copy()
c2 = list(original)
c3 = original[:]

# adding 40 to original and changing first item using ref
original.append(40)
ref[0] = 99

print(original, ref, c1, c2, c3)

# Only 'original' and 'ref' changed because 'ref' is not a new copy, it points to the exact same list in memory.
#  c1, c2, and c3 are real independent copies so they stayed the same.

