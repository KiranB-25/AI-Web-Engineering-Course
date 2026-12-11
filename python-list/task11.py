"""This program finds the second highest number in the list
"""
#create a list of numbers
scores = [45, 82, 67, 91, 73]

#find the second highest number in the list with a loop 
# don't use sort() or max()
highest = scores[0]
second_highest = scores[0]

for score in scores:
    if score > highest:
        second_highest = highest
        highest = score
    elif score > second_highest and score != highest:
        second_highest = score

print(f"Second highest: {second_highest}")