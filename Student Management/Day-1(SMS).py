import json


# Load students from file
def load_students():

    try:
        with open("students.json", "r") as file:
            return json.load(file)

    except:
        return []


# Save students to file
def save_students(students):

    with open("students.json", "w") as file:
        json.dump(students, file, indent=4)


# Add student
def add_student(students):

    roll = input("Enter roll number: ")

    # Check duplicate roll number
    for student in students:

        if student["roll"] == roll:
            print("Roll number already exists!")
            return

    name = input("Enter name: ")
    age = int(input("Enter age: "))
    course = input("Enter course: ")
    marks = float(input("Enter marks: "))

    student = {
        "roll": roll,
        "name": name,
        "age": age,
        "course": course,
        "marks": marks
    }

    students.append(student)

    print("Student added successfully!")


# View students
def view_students(students):

    for student in students:

        print("Roll:", student["roll"])
        print("Name:", student["name"])
        print("Age:", student["age"])
        print("Course:", student["course"])
        print("Marks:", student["marks"])
        print("----------------")


# Search student
def search_student(students):

    roll = input("Enter roll number: ")

    for student in students:

        if student["roll"] == roll:

            print("Student Found")
            print("Name:", student["name"])
            print("Age:", student["age"])
            print("Course:", student["course"])
            print("Marks:", student["marks"])

            return

    print("Student not found")


# Update student
def update_student(students):

    roll = input("Enter roll number: ")

    for student in students:

        if student["roll"] == roll:

            student["name"] = input("Enter new name: ")
            student["age"] = int(input("Enter new age: "))
            student["course"] = input("Enter new course: ")
            student["marks"] = float(input("Enter new marks: "))

            print("Student updated!")
            return

    print("Student not found")


# Delete student
def delete_student(students):

    roll = input("Enter roll number: ")

    for student in students:

        if student["roll"] == roll:

            students.remove(student)

            print("Student deleted!")
            return

    print("Student not found")


# Load students before starting menu
students = load_students()


# Main menu
while True:

    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        add_student(students)
        save_students(students)

    elif choice == "2":

        view_students(students)

    elif choice == "3":

        search_student(students)

    elif choice == "4":

        update_student(students)
        save_students(students)

    elif choice == "5":

        delete_student(students)
        save_students(students)

    elif choice == "6":

        print("Thank you!")
        break

    else:

        print("Invalid choice!")
print(students)
