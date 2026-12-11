"""This program performs the updating , removing and 
adding the items of list by various list methods
"""

#create a list of colors
colors = ["red", "green", "blue", "yellow", "black"]

#change index 1 to 'white
colors[1] = "white"
print(colors)

#replace the range [2:4] with 'pink , purple'
colors[2:4] = ["pink", "purple"]
print(colors)

#replace [1:2] with 'gold', 'silver'
colors[1:2] = ["gold", "silver"]
print(colors)

#replace [0:3] with one item 'orange'
colors[0:3] = ["orange"]
print(colors)