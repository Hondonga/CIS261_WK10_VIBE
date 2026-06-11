# Anotida Hondonga
# CIS261
# WK10 VIBE Coding
# Student Grade Calculator

FILENAME = "student_grades.txt"

class Student:
    """Represents a student with scores, average, and letter grade."""

    def __init__(self, name: str, student_id: str, test1: float, test2: float, test3: float):
        self.name = name.strip()
        self.student_id = student_id.strip()
        self.test1 = test1
        self.test2 = test2
        self.test3 = test3
        self.average = 0.0
        self.grade = ""
        self.calculate_average_and_grade()

    def calculate_average_and_grade(self):
        """Calculate the student's numeric average and letter grade."""
        self.average = round((self.test1 + self.test2 + self.test3) / 3.0, 2)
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

    def to_file_line(self) -> str:
        """Return a string suitable for saving to the data file."""
        return f"{self.name}|{self.student_id}|{self.test1:.2f}|{self.test2:.2f}|{self.test3:.2f}|{self.average:.2f}|{self.grade}\n"

    def formatted_row(self) -> str:
        """Return a formatted row string for display."""
        return f"{self.name:<20} {self.student_id:<10} {self.test1:>7.2f} {self.test2:>7.2f} {self.test3:>7.2f} {self.average:>8.2f} {self.grade:>5}"


def load_students() -> list:
    """Load students from the grades file, handling missing or malformed files."""
    students = []
    try:
        with open(FILENAME, "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                stripped = line.strip()
                if not stripped:
                    continue
                parts = stripped.split("|")
                if len(parts) != 7:
                    print(f"Skipping invalid line {line_number} in {FILENAME}.")
                    continue
                try:
                    name, student_id, test1, test2, test3, average, grade = parts
                    student = Student(name, student_id, float(test1), float(test2), float(test3))
                    students.append(student)
                except ValueError:
                    print(f"Skipping malformed values on line {line_number} in {FILENAME}.")
    except FileNotFoundError:
        print(f"No existing data file found. A new {FILENAME} will be created when saving.")
    except IOError as error:
        print(f"Error reading {FILENAME}: {error}")
    return students


def save_students(students: list):
    """Save all students to the grades file."""
    try:
        with open(FILENAME, "w", encoding="utf-8") as file:
            for student in students:
                file.write(student.to_file_line())
    except IOError as error:
        print(f"Error saving to {FILENAME}: {error}")


def get_float_input(prompt: str) -> float:
    """Request a floating-point score from the user with validation."""
    while True:
        value = input(prompt).strip()
        try:
            score = float(value)
            if score < 0 or score > 100:
                print("Score must be between 0 and 100.")
                continue
            return score
        except ValueError:
            print("Please enter a valid numeric score.")


def add_student(students: list):
    """Add a new student by prompting the user for information."""
    name = input("Enter student name: ").strip()
    student_id = input("Enter student ID: ").strip()
    test1 = get_float_input("Enter score for Test 1: ")
    test2 = get_float_input("Enter score for Test 2: ")
    test3 = get_float_input("Enter score for Test 3: ")
    student = Student(name, student_id, test1, test2, test3)
    students.append(student)
    print(f"Added {student.name} with average {student.average:.2f} and grade {student.grade}.")


def display_students(students: list):
    """Display all students in a table layout."""
    if not students:
        print("No students to display.")
        return
    print("\nStudent Grade Report")
    print("=======================================================================")
    print("Name                 ID         Test1   Test2   Test3   Average Grade")
    print("-----------------------------------------------------------------------")
    for student in students:
        print(student.formatted_row())
    print("=======================================================================")


def search_students(students: list):
    """Search students by name ignoring capitalization."""
    query = input("Enter name to search: ").strip().lower()
    matches = [student for student in students if query in student.name.lower()]
    if not matches:
        print("No students matched that name.")
        return
    print(f"\nFound {len(matches)} matching student(s):")
    print("Name                 ID         Test1   Test2   Test3   Average Grade")
    print("-----------------------------------------------------------------------")
    for student in matches:
        print(student.formatted_row())


def show_statistics(students: list):
    """Show highest, lowest, and overall class averages."""
    if not students:
        print("No students available for statistics.")
        return
    averages = [student.average for student in students]
    highest = max(averages)
    lowest = min(averages)
    overall = round(sum(averages) / len(averages), 2)
    print("\nClass Statistics")
    print(f"Highest average: {highest:.2f}")
    print(f"Lowest average:  {lowest:.2f}")
    print(f"Overall average: {overall:.2f}")


def print_menu():
    """Print the main menu options."""
    print("\nStudent Grade Calculator")
    print("1. Add new student")
    print("2. Display all students")
    print("3. Search students by name")
    print("4. Show class statistics")
    print("5. Save and exit")


def main():
    """Main program loop for the student grade calculator."""
    students = load_students()
    while True:
        print_menu()
        choice = input("Choose an option (1-5) or press ESC to exit: ").strip()
        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            search_students(students)
        elif choice == "4":
            show_statistics(students)
        elif choice == "5" or choice == "\x1b":
            save_students(students)
            print(f"Student data saved to {FILENAME}. Goodbye!")
            break
        else:
            print("Invalid selection. Please choose a number from 1 to 5, or press ESC to exit.")


if __name__ == "__main__":
    main()
