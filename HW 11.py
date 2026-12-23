# HW 11 - Type hinting and Faker

import random
from faker import Faker

fake = Faker()


def generate_student(student_id: int) -> dict[str, int | str]:
    return {
        "ID": student_id,
        "first_name": fake.first_name(),
        "last_name": fake.last_name(),
        "age": random.randint(18, 80),
    }


def generate_students(count: int) -> list[dict[str, int | str]]:
    return [generate_student(i) for i in range(1, count + 1)]


print(generate_student(7))
print()

for student in generate_students(5):
    print(student)
