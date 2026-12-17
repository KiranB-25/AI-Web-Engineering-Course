"""This program takes temperature in celcius
as input and prints the advice according to temperature
"""

#take temperature as input from the user 

temp = float(input("Enter temperature in celcius..."))

if temp < 10 :
    print("Cold, wear a jacket")
elif 10 < temp <= 25:
    print("Pleasant...")
elif 25 < temp <= 35:
    print("Warm")
else:
    print("Very hot, stay hydrated")