"""This program calculates total , average, highest, lowest 
and marks above than 70 
"""

#create list of marks

marks = [78, 92, 65, 88, 54]

#print total marks
total = sum(marks)
print("Total marks: ", total)

#print averege marks
avg = total/len(marks)
print("average marks:", avg)

#print highest marks
highest = max(marks)
print("Highest marks:", highest)

#print lowest marks
lowest = min(marks)
print("Lowest marks:", lowest)

#print marks above than 70

for mark in marks:
    if mark > 70:
        print(f"Marks above than 70: {mark}")