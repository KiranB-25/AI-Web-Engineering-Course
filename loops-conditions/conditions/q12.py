"""This program calculates ride fare based on distance (km) and time of day (0-23)
"""

# take distance and hour from the user
km = float(input("Enter distance in km: "))
hour = int(input("Enter hour 0-23: "))

# calculate base fare
fare = 100 + (40 * km)

# add 20% night extra fare if hour is 22 or later, or before 6
if hour >= 22 or hour < 6:
    fare = fare + (fare * 0.20)

print(f"Final fare: Rs {fare}")
