"""This program uses the methods 
startswith(), endswith(), isdigit() and 
isalpha()
"""
city = "Bahawalpur"

print(city.startswith("Baha"))
print(city.endswith("pur"))

numbers = "2026"
digits  = "20 26"

print(numbers.isdigit())
print(digits.isdigit())  # becuase it contains the space between the numbers so space is not a digit

city_name = "Lahore"
city_info = "Lahore2026"

print(city_name.isalpha())
print(city_info.isalpha())