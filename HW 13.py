# HW 13 - Generators

# Task 1: Countdown generator

def countdown(n: int):
    while n >= 1:
        yield n
        n -= 1


for number in countdown(5):
    print(number)

print("=" * 20)


# Task 2: Fibonacci generator

def fibonacci(n: int):
    a, b = 0, 1

    for _ in range(n):
        yield a
        a, b = b, a + b


for number in fibonacci(10):
    print(number)
