# Class Marks Analyzer
# This program analyzes the marks of a whole class.


# This function validates the number of students.
def get_student_count():
    while True:
        try:
            count = int(input("Enter the number of students: "))

            if count > 0:
                return count
            else:
                print("Please enter a number greater than zero.")

        except ValueError:
            print("Invalid input! Enter a whole number.")


# This function validates marks between 0 and 100.
def get_valid_mark(student_name):
    while True:
        try:
            mark = int(input(f"Enter marks for {student_name}: "))

            if 0 <= mark <= 100:
                return mark
            else:
                print("Invalid marks! Enter marks between 0 and 100.")

        except ValueError:
            print("Invalid input! Please enter numbers only.")


# This function displays the complete class analysis.
def analyze_class(names, marks):
    # Calculate class statistics.
    total_marks = sum(marks)
    student_count = len(marks)
    average = total_marks / student_count

    highest_marks = max(marks)
    lowest_marks = min(marks)

    # Find students with the highest and lowest marks.
    highest_students = [
        names[i] for i in range(student_count)
        if marks[i] == highest_marks
    ]

    lowest_students = [
        names[i] for i in range(student_count)
        if marks[i] == lowest_marks
    ]

    # Count passed and failed students.
    passed = sum(1 for mark in marks if mark >= 50)
    failed = student_count - passed

    # Find students scoring above the class average.
    above_average = [
        names[i] for i in range(student_count)
        if marks[i] > average
    ]

    # Sort marks from highest to lowest.
    sorted_marks = sorted(marks, reverse=True)

    # Display class analysis.
    print("\n" + "=" * 45)
    print("             CLASS MARKS ANALYZER")
    print("=" * 45)

    print(f"Total Students       : {student_count}")
    print(f"Total Class Marks    : {total_marks}")
    print(f"Class Average        : {average:.2f}")
    print(f"Highest Marks        : {highest_marks}")
    print(f"Highest Scorer(s)    : {', '.join(highest_students)}")
    print(f"Lowest Marks         : {lowest_marks}")
    print(f"Lowest Scorer(s)     : {', '.join(lowest_students)}")

    print("-" * 45)
    print(f"Students Passed      : {passed}")
    print(f"Students Failed      : {failed}")
    print("-" * 45)

    print("Students Above Class Average:")
    if above_average:
        for name in above_average:
            print(f"- {name}")
    else:
        print("No students scored above the class average.")

    print("-" * 45)
    print("Marks Sorted (Highest to Lowest):")
    print(sorted_marks)
    print("=" * 45)


# This function collects student names and marks.
def main():
    print("\n===== CLASS MARKS ANALYZER =====\n")

    # Create two empty lists.
    student_names = []
    student_marks = []

    # Get the total number of students.
    number_of_students = get_student_count()

    # Collect student information.
    for i in range(number_of_students):
        print(f"\nStudent {i + 1}")

        # Get and store student name.
        while True:
            name = input("Enter student name: ").strip()

            if name:
                student_names.append(name.title())
                break
            else:
                print("Name cannot be empty!")

        # Get and store valid student marks.
        mark = get_valid_mark(student_names[-1])
        student_marks.append(mark)

    # Analyze the collected class data.
    analyze_class(student_names, student_marks)


# Start the program.
if __name__ == "__main__":
    main()
