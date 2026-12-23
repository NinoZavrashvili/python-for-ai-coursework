# HW 10 - Functions advanced

import string
from functools import reduce


# Task 1: ask for numbers N times (5 by default) and return the sum

def sum_of_inputs(count: int = 5) -> float:
    total = 0

    for i in range(count):
        number = float(input(f"Enter number {i + 1}: "))
        total += number

    return total


print(f"Sum: {sum_of_inputs(3)}")
print(f"Sum: {sum_of_inputs()}")


# Task 2: any amount of integers -> list of odd and list of even numbers

def split_odd_even(*numbers: int) -> tuple[list[int], list[int]]:
    odd_numbers = []
    even_numbers = []

    for number in numbers:
        if number % 2 == 0:
            even_numbers.append(number)
        else:
            odd_numbers.append(number)

    return odd_numbers, even_numbers


odd, even = split_odd_even(1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
print(f"Odd: {odd}")
print(f"Even: {even}")


# Task 3: count words in a sentence (case insensitive)

def count_words(sentence: str) -> dict[str, int]:
    words_count = {}

    for word in sentence.lower().split():
        word = word.strip(string.punctuation)

        if word == "":
            continue

        if word in words_count:
            words_count[word] += 1
        else:
            words_count[word] = 1

    return words_count


user_sentence = input("Enter a sentence: ")
print(count_words(user_sentence))


# Task 4: filter, map, sorted, reduce

products = [
    {"name": "Laptop", "price": 1200},
    {"name": "Mouse", "price": 15},
    {"name": "Keyboard", "price": 25},
    {"name": "Monitor", "price": 150},
    {"name": "Power", "price": 100},
    {"name": "Pad", "price": 10},
]

cheap_products = list(filter(lambda product: product["price"] < 100, products))
print(f"Cheaper than 100: {cheap_products}")

names_and_prices = list(map(lambda product: f"{product['name']}: {product['price']}", products))
print(f"Names and prices: {names_and_prices}")

sorted_products = sorted(products, key=lambda product: product["price"])
print(f"Sorted by price: {sorted_products}")

total_price = reduce(lambda total, product: total + product["price"], products, 0)
print(f"Total price: {total_price}")


# Task 5: recursive sum from 1 to n

def recursive_sum(n: int) -> int:
    if n <= 1:
        return n
    return n + recursive_sum(n - 1)


print(f"Sum from 1 to 10: {recursive_sum(10)}")
