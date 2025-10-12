# hello.py
def calculate_grade(marks):
    if marks >= 90:
        return "A+"
    elif marks >= 80:
        return "A"
    elif marks >= 70:
        return "B+"
    elif marks >= 60:
        return "B"
    elif marks >= 50:
        return "C"
    else:
        return "F"

def greet_student(name, marks):
    grade = calculate_grade(marks)
    return f"{name}, your grade is {grade}"

if __name__ == "__main__":
    students = {
        "Archita": 95,
        "Rohan": 82,
        "Priya": 76,
        "Ankit": 61,
        "Sneha": 45
    }

    print("Student Grades Report")
    print("=====================")
    for name, marks in students.items():
        print(greet_student(name, marks))

    print("\nCI/CD test — Archita")
