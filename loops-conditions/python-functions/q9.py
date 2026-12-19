#create a generator function

def even_numbers(limit):
    #start checking from zero
    num = 0

    while num <= limit:
        if num % 2 == 0:
            yield num
        num +=1

for number in even_numbers(10):
    print(number)


# def even_numbers(limit):
#     """Yield even numbers starting from 0 up to the given limit."""
#     # Start checking from 0
#     num = 0
    
#     # Keep going until we pass the limit
#     while num <= limit:
#         # Check if the number is even
#         if num % 2 == 0:
#             yield num
#         # Move to the next number
#         num += 1

# # Example: Print even numbers up to 10
# for number in even_numbers(10):
#     print(number)


