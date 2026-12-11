"""This program unpacks a nested tuple, add a new mark, sort high to low 
and print results.
"""

# create a tuple of record
record = ("BSCS-07", "Bilal", (78, 85, 90))

# unpack the main tuple
roll, name, marks = record

print(roll, name, marks)

# convert marks tuple to list so we can add 88 and sort it
marks_list = list(marks)
marks_list.append(88)
marks_list.sort(reverse=True)

# print roll, name, sorted marks, highest mark (index 0), and total marks count
print(roll, name, marks_list, marks_list[0], len(marks_list))
