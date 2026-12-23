# HW 12 - Decorators

from functools import wraps


# Task 1: transaction with a 1 GEL commission decorator

def commission(func):
    @wraps(func)
    def wrapper(balance: float, amount: float):
        fee = 1
        total = amount + fee

        if total > balance:
            return f"Error: not enough money! Needed {total} GEL, balance is {balance} GEL"

        return func(balance, total)

    return wrapper


@commission
def transaction(balance: float, amount: float) -> float:
    return balance - amount


print(transaction(100, 30))   # 100 - 30 - 1 = 69
print(transaction(20, 20))    # error: needs 21


# Task 2: count how many times a function was called

def count_calls(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        print(f"{func.__name__} was called {wrapper.calls} time(s)")
        return func(*args, **kwargs)

    wrapper.calls = 0
    return wrapper


@count_calls
def say_hello(name: str) -> None:
    print(f"Hello {name}!")


say_hello("Otar")
say_hello("Nino")
say_hello("Alex")
