# Student Result Card Generator
# This program generates a result card for one student.


# This function validates marks between 0 and 100.
def get_valid_marks(subject):
    while True:
        try:
            marks = int(input(f"Enter marks for {subject}: "))

            if 0 <= marks <= 100:
                return marks
            else:
                print("Invalid marks! Enter marks between 0 and 100.")

        except ValueError:
            print("Invalid input! Please enter numbers only.")


# This function calculates the percentage.
def calculate_percentage(total, max_total):
    return (total / max_total) * 100


# This function assigns a grade according to percentage.
def get_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "Fail"


# This function cleans and formats the student's name.
def format_name(name):
    return name.strip().title()


# This function runs the complete result card program.
def main():
    print("\n===== STUDENT RESULT CARD GENERATOR =====\n")

    # Get and validate student name.
    while True:
        student_name = input("Enter student name: ")

        if student_name.strip():
            student_name = format_name(student_name)
            break
        else:
            print("Name cannot be empty!")

    # Get and validate roll number.
    while True:
        roll_number = input("Enter roll number: ").strip()

        if roll_number.isdigit():
            break
        else:
            print("Invalid roll number! Digits only.")

    # Store subject names and marks.
    subjects = ["English", "Mathematics", "Computer", "Physics", "Chemistry"]
    marks_list = []

    for subject in subjects:
        marks = get_valid_marks(subject)
        marks_list.append(marks)

    # Calculate total and percentage.
    total_marks = sum(marks_list)
    max_total = len(subjects) * 100
    percentage = calculate_percentage(total_marks, max_total)

    # Calculate grade and check the passing condition.
    grade = get_grade(percentage)

    if all(mark >= 40 for mark in marks_list):
        result = "Pass"
    else:
        result = "Fail"
        grade = "Fail"

    # Display the final result card.
    print("\n" + "=" * 42)
    print("             STUDENT RESULT CARD")
    print("=" * 42)

    print(f"Student Name : {student_name}")
    print(f"Roll Number  : {roll_number}")

    print("-" * 42)
    print(f"{'Subject':<20}{'Marks':>15}")
    print("-" * 42)

    for subject, marks in zip(subjects, marks_list):
        print(f"{subject:<20}{marks:>15}")

    print("-" * 42)
    print(f"Total Marks  : {total_marks}/{max_total}")
    print(f"Percentage   : {percentage:.2f}%")
    print(f"Grade        : {grade}")
    print(f"Result       : {result}")

    print("=" * 42)
    print("       Result Card Generated Successfully!")
    print("=" * 42)


# Start the program.
if __name__ == "__main__":
    main()
