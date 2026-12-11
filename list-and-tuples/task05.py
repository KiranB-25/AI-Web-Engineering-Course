"""This program build timetable using
various list methods
"""

#create a subject list
subjects = ["English", "Maths"]

#print subjects
print(subjects)

#append 'Physics'
subjects.append("Physics")
print(subjects)

#insert 'Urdu at index 1
subjects.insert(1, "Urdu")
print(subjects)

#extend with tuple (chemistry, 'Biology')
subjects.extend(("Chemistry", "Biology"))
print(subjects)

#extend with list ['computer'] with lenght
subjects.extend(["Computer"])
print(subjects)
print(len(subjects))

