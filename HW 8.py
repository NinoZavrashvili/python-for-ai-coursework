# HW 8 - Dictionaries

# Task 1: dictionary of squares from 1 to 10

squares = {}

for number in range(1, 11):
    squares[number] = number ** 2

print(squares)


# Task 2: count favorite fruits until "stop"

fruits = {}

while True:
    fruit = input("Enter your favorite fruit: ")

    if fruit == "stop":
        break

    if fruit in fruits:
        fruits[fruit] += 1
    else:
        fruits[fruit] = 1

print(fruits)
