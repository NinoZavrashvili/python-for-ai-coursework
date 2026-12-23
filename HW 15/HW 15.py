# HW 15 - Files

import csv


# Task 1: write names to a file until "stop"

def save_names(file_name: str = "names.txt") -> None:
    number = 1

    with open(file_name, "w", encoding="utf-8") as file:
        while True:
            first_name = input("Enter your first name: ")

            if first_name == "stop":
                break

            last_name = input("Enter your last name: ")
            file.write(f"{number}. {first_name} {last_name}\n")
            number += 1


# Task 2: split persons.txt into younger than 50 and 50+

def split_persons_by_age() -> None:
    with open("persons.txt", "r", encoding="utf-8") as file:
        lines = file.readlines()

    younger = []
    older = []

    for line in lines:
        if line.strip() == "":
            continue

        age = int(line.split(",")[1])

        if age < 50:
            younger.append(line)
        else:
            older.append(line)

    with open("younger_than_50.txt", "w", encoding="utf-8") as file:
        file.writelines(younger)

    with open("older_than_50.txt", "w", encoding="utf-8") as file:
        file.writelines(older)


# Task 3: ask N people and write them to a CSV with DictWriter

def save_people_to_csv(count: int, file_name: str = "people.csv") -> None:
    people = []

    for i in range(1, count + 1):
        first_name = input("Enter first name: ")
        last_name = input("Enter last name: ")

        while True:
            try:
                age = int(input("Enter age: "))
                break
            except ValueError:
                print("Age must be a whole number! Try again.")

        people.append({
            "ID": i,
            "first_name": first_name,
            "last_name": last_name,
            "age": age,
        })

    with open(file_name, "w", newline="", encoding="utf-8") as file:
        dict_writer = csv.DictWriter(file, fieldnames=["ID", "first_name", "last_name", "age"])
        dict_writer.writeheader()
        dict_writer.writerows(people)


# Task 4: split students.csv into failed and passed with DictReader / DictWriter

def split_students_by_grade() -> None:
    failed = []
    passed = []

    with open("students.csv", "r", encoding="utf-8") as file:
        dict_reader = csv.DictReader(file)
        headers = dict_reader.fieldnames

        for student in dict_reader:
            if int(student["Grade"]) < 50:
                failed.append(student)
            else:
                passed.append(student)

    with open("failed_students.csv", "w", newline="", encoding="utf-8") as file:
        dict_writer = csv.DictWriter(file, fieldnames=headers)
        dict_writer.writeheader()
        dict_writer.writerows(failed)

    with open("passed_students.csv", "w", newline="", encoding="utf-8") as file:
        dict_writer = csv.DictWriter(file, fieldnames=headers)
        dict_writer.writeheader()
        dict_writer.writerows(passed)


save_names()
split_persons_by_age()
save_people_to_csv(2)
split_students_by_grade()
print("Done!")
