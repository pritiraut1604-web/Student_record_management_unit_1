"""Student Record and Academic Management System (console prototype)."""
import json
from pathlib import Path

DATA_FILE = Path(__file__).with_name("students.json")


def calculate_average(marks):
    """Return average of marks, or 0 when no marks are supplied."""
    return sum(marks) / len(marks) if marks else 0.0


def calculate_grade(average):
    """Grade scale used by this prototype (assumption for demonstration)."""
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    if average >= 50:
        return "E"
    return "F"


def load_students():
    """Load saved records; start with an empty list if no data file exists."""
    if not DATA_FILE.exists():
        return []
    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)
        return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        print("Warning: could not read saved records; starting with an empty list.")
        return []


def save_students(students):
    """Save records to local JSON file."""
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(students, file, indent=2, ensure_ascii=False)


def add_student(students):
    print("\n--- Add Student ---")
    roll = input("Roll number: ").strip()
    if not roll:
        print("Error: roll number cannot be empty.")
        return
    if any(s["roll_number"].lower() == roll.lower() for s in students):
        print("Error: roll number already exists.")
        return
    name = input("Student name: ").strip()
    department = input("Department: ").strip()
    try:
        semester = int(input("Semester (1-8): ").strip())
        if not 1 <= semester <= 8:
            raise ValueError
        marks_text = input("Marks separated by commas (e.g. 78,82,90): ").strip()
        marks = [float(m.strip()) for m in marks_text.split(",") if m.strip()]
        if not marks or any(m < 0 or m > 100 for m in marks):
            raise ValueError
        attendance = float(input("Attendance percentage (0-100): ").strip())
        if not 0 <= attendance <= 100:
            raise ValueError
    except ValueError:
        print("Error: enter valid semester, marks (0-100), and attendance (0-100).")
        return
    if not name or not department:
        print("Error: name and department cannot be empty.")
        return
    record = {
        "roll_number": roll,
        "name": name,
        "department": department,
        "semester": semester,
        "marks": marks,
        "attendance": attendance,
    }
    students.append(record)
    save_students(students)
    print(f"Student {name} added successfully.")


def format_student(student):
    avg = calculate_average(student["marks"])
    return (f"Roll: {student['roll_number']} | Name: {student['name']} | "
            f"Department: {student['department']} | Semester: {student['semester']} | "
            f"Average: {avg:.2f} | Grade: {calculate_grade(avg)} | "
            f"Attendance: {student['attendance']:.1f}%")


def display_students(students):
    print("\n--- Student Records ---")
    if not students:
        print("No student records available.")
        return
    for student in students:
        print(format_student(student))


def search_student(students):
    roll = input("Enter roll number to search: ").strip()
    student = next((s for s in students if s["roll_number"].lower() == roll.lower()), None)
    if student:
        print(format_student(student))
        print("Marks:", ", ".join(f"{m:g}" for m in student["marks"]))
    else:
        print("Student record not found.")


def show_menu():
    print("\n=== STUDENT RECORD & ACADEMIC MANAGEMENT ===")
    print("1. Add student")
    print("2. Display all students")
    print("3. Search student by roll number")
    print("4. Calculate average and grade")
    print("5. Exit")


def main():
    students = load_students()
    while True:
        show_menu()
        choice = input("Choose (1-5): ").strip()
        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            roll = input("Enter roll number: ").strip()
            student = next((s for s in students if s["roll_number"].lower() == roll.lower()), None)
            if student:
                avg = calculate_average(student["marks"])
                print(f"Average: {avg:.2f} | Grade: {calculate_grade(avg)}")
            else:
                print("Student record not found.")
        elif choice == "5":
            print("Thank you. Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1-5.")


if __name__ == "__main__":
    main()
