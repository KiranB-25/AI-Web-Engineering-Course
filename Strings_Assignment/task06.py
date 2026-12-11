"""This program checks the membership of 
word in a sentence using the membership operators 
(in and not in)
"""

sentence = "Python is easy and fun!"
word = "easy"
# check the membership

print("easy" in sentence)
print("hard" in sentence)

if "fun" in sentence:
    print("Yes,'fun' is present!")
if "boring" not in sentence:
    print("No, 'boring' is NOT present.")

    
