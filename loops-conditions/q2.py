"""This program prints the city name having more than
six letters
"""
# create a list of cities

cities = ["Lahore", "Multan", "Karachi", "Quetta", "Peshawar", "Bahawalpur"]

for city in cities:
    if len(city) > 6:
        print(city, end=" ")
