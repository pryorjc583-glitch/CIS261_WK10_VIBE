#James Pryor
#CIS261
#WK10 VIBE Coding

"""A console program for managing student grades."""


class Student:
    """Store a student's information and calculated grade data."""

    def __init__(self, name, student_id, test_scores):
        self.name = name
        self.id = student_id
        self.test_scores = test_scores
        self.average = self.calculate_average()
        self.grade = self.calculate_letter_grade()

    def calculate_average(self):
        """Calculate and return the average of the three test scores."""
        self.average = sum(self.test_scores) / len(self.test_scores)
        return self.average

    def calculate_letter_grade(self):
        """Calculate and return the letter grade for the average."""
        if self.average >= 90:
            self.grade = "A"
        elif self.average >= 80:
            self.grade = "B"
        elif self.average >= 70:
            self.grade = "C"
        elif self.average >= 60:
            self.grade = "D"
        else:
            self.grade = "F"
        return self.grade


def prompt_for_score(test_number):
    """Prompt until the user enters a valid test score."""
    while True:
        try:
            score = float(input(f"Enter Test {test_number} score (0-100): "))
        except ValueError:
            print("Please enter a number.")
            continue

        if 0 <= score <= 100:
            return score
        print("The score must be between 0 and 100.")


def add_student(students):
    """Prompt for and add a student record."""
    name = input("Enter student name: ").strip()
    student_id = input("Enter student ID: ").strip()

    if not name:
        print("Student name cannot be empty.")
        return
    if not student_id:
        print("Student ID cannot be empty.")
        return
    if any(student.id.casefold() == student_id.casefold() for student in students):
        print("A student with that ID already exists.")
        return

    test_scores = [prompt_for_score(number) for number in range(1, 4)]
    students.append(Student(name, student_id, test_scores))
    print(f"Added {name}.")


def display_students(students):
    """Display all students in a formatted table."""
    if not students:
        print("No student records are available.")
        return

    headers = ("Name", "ID", "Test 1", "Test 2", "Test 3", "Average", "Grade")
    rows = [
        (
            student.name,
            student.id,
            f"{student.test_scores[0]:.2f}",
            f"{student.test_scores[1]:.2f}",
            f"{student.test_scores[2]:.2f}",
            f"{student.average:.2f}",
            student.grade,
        )
        for student in students
    ]
    widths = [
        max(len(headers[index]), *(len(row[index]) for row in rows))
        for index in range(len(headers))
    ]

    def format_row(row):
        return " | ".join(
            value.ljust(widths[index]) for index, value in enumerate(row)
        )

    print()
    print(format_row(headers))
    print("-+-".join("-" * width for width in widths))
    for row in rows:
        print(format_row(row))


def display_menu():
    """Display the available actions."""
    print("\nStudent Grade Calculator")
    print("1. Add a student")
    print("2. Display all students")
    print("3. Exit")


def main():
    """Run the student grade calculator."""
    students = []

    while True:
        display_menu()
        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1 through 3.")


if __name__ == "__main__":
    main()
