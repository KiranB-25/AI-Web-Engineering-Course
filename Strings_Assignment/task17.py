"""This program uses the string methods
count() and find()
"""

text = "banana bread"
count = 0

for char in text:
    if 'a'== char:
        count +=1

print(f"'a' appears {count} times in text!")

print(text.find("bread"))
print(text.find("cake"))