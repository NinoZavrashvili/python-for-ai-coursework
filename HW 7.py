#1
# print("Program Started")

# numbers = [8, 10, 6, 19, 91]
# total = 0 
# count = 0

# for number in numbers:
#     total += number
#     count += 1 

# average = total / count
# print(f"Average: {average}")
# print(f"Sum: {total}")

# print("Program Ended")

#2
# print("Program Started")

# items = ['a', 'b', 2, 4, 2, 'c', 'j', 1, 'b', 'd', 'c', 4, 1]
# unique_items = []

# for item in items:
#     if item not in unique_items:
#         unique_items.append(item)

# print(f"Original List: {items}")
# print(f"Unique Items: {unique_items}")

# print("Program Ended")

#3

# print("Program Started")

# import random

# numbers = [random.randint(-50,50) for _ in range(20)]
# even_numbers = [number for number in numbers if number % 2 == 0]

# print(f"All Numbers: {numbers}")
# print(f"Even Numbers: {even_numbers}")

# print("Program Ended")

# #4
# print("Program Started")

# persons = [
#     ('Kelly', 'Simpson', 26),
#     ('Erika', 'Stephens', 24),
#     ('Cheryl', 'Dunn', 30),
#     ('Amy', 'Larsen', 49),
#     ('Christine', 'Gordon', 23),
#     ('Monica', 'Huff', 38),
#     ('David', 'Nixon', 36),
#     ('Cindy', 'Escobar', 41),
#     ('Cindy', 'White', 33), 
#     ('Joel', 'Hall', 43),
#     ('Steven', 'Winters', 28),
#     ('Alex', 'Cole', 68),
#     ('Alex', 'Smith', 32),
#     ('Alex', 'White', 42),
#     ('Brittany', 'Thompson', 18),
#     ('Ernest', 'Young', 43),
#     ('Traci', 'Wells', 38),
#     ('Andrew', 'Flores', 61),
#     ('Christopher', 'Lewis', 29),
#     ('Kevin', 'Willis', 57),
#     ('Kayla', 'Lucas', 28),
#     ('Michelle', 'Rush', 43),
#     ('Thomas', 'Mason', 37)
# ]

# print("Type 'stop' to exit.")

# while True:
#     name = input("Enter a name: ")
#     if name == "stop":
#         break
#     people_with_name = [person for person in persons if person[0] == name]
#     if not people_with_name:
#         print(f"The name {name} was not in the list.")
#         continue

#     surname = input("Enter a surname: ")

#     if surname == "stop":
#         break

#     found = False
#     for first_name, last_name, age in people_with_name:
#         if last_name == surname:
#             print(f"{first_name} {last_name} is {age} years old.")
#             found = True
#             break
#     if not found:
#         print(f"The surname {surname} is not in the list for {name}.")

#print("Program Ended")