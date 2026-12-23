# HW 9 - Functions

# Task 1: products

products = [
    {"cola": {"price": 1.5, "quantity": 10}},
    {"fanta": {"price": 2.5, "quantity": 5}},
    {"snickers": {"price": 3.5, "quantity": 12}},
    {"water": {"price": 4.5, "quantity": 8}},
    {"beer": {"price": 6.5, "quantity": 5}},
]

# a. print all product names
for product in products:
    for name in product:
        print(name)

# b. total value of all products (price * quantity)
total = 0

for product in products:
    for name, info in product.items():
        total += info["price"] * info["quantity"]

print(f"Total value: {total}")


# Task 2: count uppercase letters and convert text to uppercase

def count_upper(text: str) -> tuple[int, str]:
    upper_count = 0

    for char in text:
        if char.isupper():
            upper_count += 1

    return upper_count, text.upper()


user_text = input("Enter a text: ")
count, upper_text = count_upper(user_text)

print(f"Uppercase letters: {count}")
print(f"Uppercase text: {upper_text}")


# Task 3: camelCase -> snake_case

def snake_case(name: str) -> str:
    result = ""

    for char in name:
        if char.isupper():
            result += "_" + char.lower()
        else:
            result += char

    return result


print(snake_case("firstName"))
print(snake_case("name"))
print(snake_case("preferredFirstName"))
print(snake_case("lastName"))
