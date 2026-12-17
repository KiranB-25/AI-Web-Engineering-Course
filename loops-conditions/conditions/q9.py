"""This program takes three sides of triangle. If any two sides add up to no more than the third,
it prints “Not a valid triangle”. Otherwise it prints its type: Equilateral (all equal), Isosceles 
(two equal) or Scalene(none equal).
"""

# take three sides from the user
side_a = int(input("Enter side 1: "))
side_b = int(input("Enter side 2: "))
side_c = int(input("Enter side 3: "))

# check if the triangle is valid first
if side_a + side_b <= side_c or side_a + side_c <= side_b or side_b + side_c <= side_a:
    print("Not a valid triangle")
elif side_a == side_b and side_b == side_c:
    print("Equilateral")
elif side_a == side_b or side_b == side_c or side_a == side_c:
    print("Isosceles")
else:
    print("Scalene")




