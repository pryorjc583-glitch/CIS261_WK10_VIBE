#James Pryor
#CIS261
#WK10 VIBE Coding

DATA_FILE = "student_grades.txt"


class EscPressed(Exception):
    """Raised when the user enters ESC."""


class Student:
    """Store a student's scores and calculated grade information."""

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


def read_input(prompt):
    """Read input and raise EscPressed if ESC is entered."""
    value = input(prompt)
    if value.casefold() == "esc" or value == "\x1b":
        raise EscPressed
    return value


def prompt_for_score(test_number):
    """Prompt until a valid test score is entered."""
    while True:
        try:
            score = float(
                read_input(f"Enter Test {test_number} score (0-100): ")
            )
        except ValueError:
            print("Please enter a valid number.")
            continue

        if 0 <= score <= 100:
            return score
        print("The score must be between 0 and 100.")


def add_student(students):
    """Prompt for and add a new student record."""
    name = read_input("Enter student name: ").strip()
    student_id = read_input("Enter student ID: ").strip()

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
    print(f"Added student: {name}")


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


def calculate_class_statistics(students):
    """Return the highest student, lowest student, and class average."""
    if not students:
        return None

    highest = max(students, key=lambda student: student.average)
    lowest = min(students, key=lambda student: student.average)
    class_average = sum(student.average for student in students) / len(students)
    return highest, lowest, class_average


def display_class_statistics(students):
    """Display the highest, lowest, and class averages."""
    statistics = calculate_class_statistics(students)
    if statistics is None:
        print("No student records are available.")
        return

    highest, lowest, class_average = statistics
    print("\nClass Statistics")
    print(f"Highest average: {highest.average:.2f} ({highest.name})")
    print(f"Lowest average:  {lowest.average:.2f} ({lowest.name})")
    print(f"Class average:   {class_average:.2f}")


def search_for_student(students):
    """Prompt for a name and display matching student records."""
    name = read_input("Enter student name to search: ").strip()
    if not name:
        print("Student name cannot be empty.")
        return

    matches = [
        student
        for student in students
        if student.name.casefold() == name.casefold()
    ]
    if not matches:
        print(f"No student named '{name}' was found.")
        return

    display_students(matches)


def view_student_record(students):
    """Prompt for a student ID and display that student's record."""
    student_id = read_input("Enter student ID: ").strip()
    if not student_id:
        print("Student ID cannot be empty.")
        return

    matches = [
        student
        for student in students
        if student.id.casefold() == student_id.casefold()
    ]
    if not matches:
        print(f"No student with ID '{student_id}' was found.")
        return

    display_students(matches)


def save_students(students, filename=DATA_FILE):
    """Save student records to the pipe-delimited data file."""
    try:
        with open(filename, "w", encoding="utf-8") as file:
            for student in students:
                fields = [
                    student.name,
                    student.id,
                    *(f"{score:.2f}" for score in student.test_scores),
                    f"{student.average:.2f}",
                    student.grade,
                ]
                file.write("|".join(fields) + "\n")
    except OSError as error:
        print(f"Could not save student records: {error}")
        return False

    print(f"Saved {len(students)} student record(s) to {filename}.")
    return True


def load_students(filename=DATA_FILE):
    """Load valid student records from the pipe-delimited data file."""
    students = []
    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                row = line.rstrip("\r\n").split("|")
                if len(row) != 7:
                    print(
                        f"Skipping invalid record on line {line_number}: "
                        "expected 7 fields."
                    )
                    continue

                name, student_id, *remaining = row
                score_values = remaining[:3]
                stored_average, stored_grade = remaining[3:]
                try:
                    test_scores = [float(value) for value in score_values]
                    average = float(stored_average)
                except ValueError:
                    print(
                        f"Skipping invalid record on line {line_number}: "
                        "scores and average must be numbers."
                    )
                    continue

                if not name.strip() or not student_id.strip():
                    print(
                        f"Skipping invalid record on line {line_number}: "
                        "name and ID cannot be empty."
                    )
                    continue
                if any(score < 0 or score > 100 for score in test_scores):
                    print(
                        f"Skipping invalid record on line {line_number}: "
                        "scores must be between 0 and 100."
                    )
                    continue

                student = Student(name, student_id, test_scores)
                if (
                    abs(student.average - average) >= 0.005
                    or student.grade != stored_grade
                ):
                    print(
                        f"Skipping invalid record on line {line_number}: "
                        "stored average or grade does not match the scores."
                    )
                    continue

                students.append(student)
    except FileNotFoundError:
        return students
    except OSError as error:
        print(f"Could not load student records: {error}")
        return students

    return students


def display_menu():
    """Display the available actions."""
    print("\nStudent Grade Calculator")
    print("1. Add Student")
    print("2. View Student Record")
    print("3. Display All Students (Table)")
    print("4. Class Statistics")
    print("5. Search Student by Name")
    print("6. Save Records")
    print("7. Exit")
    print("Press ESC to exit at any prompt")


def main():
    """Run the student grade calculator."""
    students = load_students()

    while True:
        display_menu()
        try:
            choice = read_input("Choose an option (1-7): ").strip()

            if choice == "1":
                add_student(students)
            elif choice == "2":
                view_student_record(students)
            elif choice == "3":
                display_students(students)
            elif choice == "4":
                display_class_statistics(students)
            elif choice == "5":
                search_for_student(students)
            elif choice == "6":
                save_students(students)
            elif choice == "7":
                print("\nGoodbye!")
                break
            else:
                print("Invalid option. Please choose 1 through 7.")
        except EscPressed:
            print("\nGoodbye!")
            break


if __name__ == "__main__":
    main()