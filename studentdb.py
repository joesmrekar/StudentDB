import os

FILE_PATH = r"c:\pyth\gradesdb.txt"

# Ensure folder exists
os.makedirs(r"c:\pyth", exist_ok=True)


class Student:
    def __init__(self, name, age, grades):
        self.name = name
        self.age = age
        self.grades = grades

    def average(self):
        return sum(self.grades) / len(self.grades)

    def display(self):
        print(f"\nName: {self.name}")
        print(f"Age: {self.age}")
        print(f"Grades: {self.grades}")
        print(f"Average: {self.average():.2f}")


def add_student():
    name = input("Enter name: ")
    age = input("Enter age: ")
    grades_input = input("Enter grades (comma separated): ")

    grades = list(map(float, grades_input.split(",")))

    # Save to file
    with open(FILE_PATH, "a") as file:
        file.write(f"{name}|{age}|{grades_input}\n")

    print("Student saved!")


def view_students():
    if not os.path.exists(FILE_PATH):
        print("No data found.")
        return

    with open(FILE_PATH, "r") as file:
        lines = file.readlines()

    if not lines:
        print("No students found.")
        return

    for line in lines:
        name, age, grades = line.strip().split("|")
        grade_list = list(map(float, grades.split(",")))

        student = Student(name, int(age), grade_list)
        student.display()



while True:
    print("\n1. Add Student")
    print("2. View Students")
    print("3. Exit")

    choice = input("Choose option: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        print("Goodbye!")
        break
    else:
        print("Invalid choice.")