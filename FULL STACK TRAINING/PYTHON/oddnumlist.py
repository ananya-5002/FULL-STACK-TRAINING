
#write a program to create a list having all odd number in between 200 to 500
#using LIST
odd_numbers = []
for number in range(200, 501, 2):  # Start from 201 (first odd), step by 2
    odd_numbers.append(number)

print(odd_numbers)
