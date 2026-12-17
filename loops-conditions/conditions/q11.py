"""This program checks the eligiblity for a student University admission
"""

#take metric , inter and entry marks from user
metric_marks = float(input("Enter metric marks : "))
inter_marks  = float(input("Enter inter marks  : "))
entry_marks  = float(input("Enter entry test  marks : "))

if metric_marks >= 60 and inter_marks >= 50 and entry_marks >= 70:
    print("Eligible")
else:
    print("Not Eligible!")

