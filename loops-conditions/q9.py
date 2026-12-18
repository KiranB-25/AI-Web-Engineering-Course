"""This program checks the average for each student
and print their result.
"""

#create the student list
students = [
    {"name": "Ali", "marks": [80, 75, 90]},
    {"name": "Sara", "marks": [95, 88, 92]},
    {"name": "Ahmed", "marks": [55, 62, 48]},
]

topper_name = ""
highest_avg = 0

for student in students:
    name = student["name"]
    marks = student["marks"]
    
    # Calculate average rounded to 2 decimal places
    avg = round(sum(marks) / len(marks), 2)
    
    # Check Pass or Fail
    if avg >= 60:
        status = "Pass"
    else:
        status = "Fail"
        
    print(f"{name} {avg} {status}")
    
    # Track the topper
    if avg > highest_avg:
        highest_avg = avg
        topper_name = name

print(f"Topper: {topper_name}")
