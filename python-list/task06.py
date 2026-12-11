"""This program rotates a list by using slicing only 
to move the first two element to the end of the list
"""
r = [1, 2, 3, 4, 5]
#rotate the list by slicing 
r = r[2:] + r[:2]
#print the rotated list 
print(r)


