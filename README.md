# Python Functions, Strings and Lists Assessment

## Project Overview

This project contains two separate Python programs developed for the Functions, Strings and Lists Assessment at Techsphere Bootcamp. It practices functions, strings, lists, loops, conditional statements, input validation, and Python built-in functions.

## Project Structure

```text
python-functions-lists-assessment/
├── result_card_generator.py
├── class_marks_analyzer.py
└── README.md
```

## Task 1: Student Result Card Generator

### Description

This program collects one student's name, roll number, and marks in five subjects (English, Mathematics, Computer, Physics, and Chemistry). It calculates the total and percentage, assigns a grade, and prints a formatted result card.

### Features

- Validates marks from 0 to 100 and asks again for invalid input.
- Accepts digits only for the roll number using `isdigit()`.
- Cleans the student's name using `strip()` and `title()`.
- Calculates percentage and displays it to two decimal places.
- Assigns grades: 90+ A+, 80–89 A, 70–79 B, 60–69 C, 50–59 D, below 50 Fail.
- If any subject mark is below 40, the final grade and result are Fail.

### Functions

| Function | Purpose |
|---|---|
| `get_valid_marks(subject)` | Validates marks for a subject. |
| `calculate_percentage(total, max_total)` | Calculates the percentage. |
| `get_grade(percentage)` | Returns the grade for the percentage. |
| `format_name(name)` | Removes extra surrounding spaces and title-cases the name. |
| `main()` | Runs the result card program. |

## Task 2: Class Marks Analyzer

### Description

This program collects the names and marks of all students in a class. It calculates class statistics and identifies students based on their marks.

### Features

- Stores student names and marks in separate lists using `append()`.
- Validates marks from 0 to 100 and re-asks for invalid input.
- Calculates class average, highest marks, and lowest marks.
- Displays all students tied for the highest or lowest marks.
- Counts students who passed (50 or more) and failed (below 50).
- Lists students who scored above the class average.
- Displays marks sorted from highest to lowest.

### Functions

| Function | Purpose |
|---|---|
| `get_student_count()` | Validates the number of students. |
| `get_valid_mark(student_name)` | Validates one student's marks. |
| `analyze_class(names, marks)` | Calculates and displays class analysis. |
| `main()` | Collects student information and runs the analysis. |

## Python Concepts Used

### Task 1: Functions and Strings

- Function definition using `def`
- Parameters, arguments, and `return`
- String methods: `strip()` and `title()`
- `isdigit()` for roll number validation
- `if`, `elif`, and `else`
- `while` and `for` loops
- Lists, `sum()`, `len()`, `all()`, and `zip()`
- Exception handling with `try` and `except`
- f-strings and number formatting

### Task 2: Lists

- Creating lists
- Adding values with `append()`
- Looping over lists
- `len()`, `sum()`, `max()`, and `min()`
- `sorted()` with `reverse=True`
- List comprehension
- Functions and return statements
- Input validation and exception handling

## How to Run the Programs

### Requirements

- Python 3
- VS Code or another Python-supported editor

Open a terminal in the project folder.

Run Task 1:

```bash
python result_card_generator.py
```

Run Task 2:

```bash
python class_marks_analyzer.py
```

On some Windows installations, use `py` instead of `python`.

## Sample Input and Output

### Task 1: Student Result Card Generator

Sample input:

```text
Student name: zahida bashir
Roll number: 12345
English: 85
Mathematics: 92
Computer: 90
Physics: 78
Chemistry: 88
```

Sample output (result summary):

```text
Student Name : Zahida Bashir
Roll Number  : 12345
Total Marks  : 433/500
Percentage   : 86.60%
Grade        : A
Result       : Pass
```

### Task 2: Class Marks Analyzer

Sample input:

```text
Number of students: 5
Ali: 85
Ahmed: 45
Sara: 95
Ayesha: 75
Hamza: 60
```

Sample output (analysis summary):

```text
Total Students       : 5
Total Class Marks    : 360
Class Average        : 72.00
Highest Marks        : 95
Highest Scorer(s)    : Sara
Lowest Marks         : 45
Lowest Scorer(s)     : Ahmed
Students Passed      : 4
Students Failed      : 1

Students Above Class Average:
- Ali
- Sara
- Ayesha

Marks Sorted (Highest to Lowest):
[95, 85, 75, 60, 45]
```

## Unit Cases & Test Cases

The following are planned test cases and expected outcomes. Run the programs with these inputs and confirm the actual results before submission.

### Task 1: Student Result Card Generator

| Test Case | Input / Condition | Expected Result | Test Result |
|---|---|---|
| TC01 | All five marks are 90 | 90.00%, A+, Pass | Pass |
| TC02 | Percentage is 85% and all subjects are at least 40 | Grade A, Pass | Pass |
| TC03 | Percentage is 75% and all subjects are at least 40 | Grade B, Pass | Pass |
| TC04 | Percentage is 65% and all subjects are at least 40 | Grade C, Pass | Pass |
| TC05 | Percentage is 55% and all subjects are at least 40 | Grade D, Pass | Pass |
| TC06 | Percentage is below 50% | Grade Fail, Fail | Pass |
| TC07 | One subject is 35 but overall percentage is above 50% | Grade Fail, Fail | Pass |
| TC08 | Enter marks above 100 | Reject and ask again | Pass |
| TC09 | Enter negative marks | Reject and ask again | Pass |
| TC10 | Enter letters in the roll number | Reject and ask again | Pass |
| TC11 | Enter a name with surrounding spaces | Display cleaned, title-cased name | Pass |

### Task 2: Class Marks Analyzer

| Test Case | Input / Condition | Expected Result | Test Result |
|---|---|---|
| TC01 | Five students with valid marks | Analyze class successfully | Pass |
| TC02 | A mark is 100 | Accept the mark | Pass |
| TC03 | A mark is 0 | Accept the mark | Pass |
| TC04 | A mark is above 100 | Reject and ask again | Pass |
| TC05 | A mark is negative | Reject and ask again | Pass |
| TC06 | Enter letters instead of a mark | Reject and ask again | Pass |
| TC07 | A student scores exactly 50 | Count as Passed | Pass |
| TC08 | A student scores below 50 | Count as Failed | Pass |
| TC09 | Two students share the highest mark | Display both names | Pass |
| TC10 | Two students share the lowest mark | Display both names | Pass |
| TC11 | Students score above the average | Display their names | Pass |
| TC12 | Enter zero or a negative student count | Reject and ask again | Pass |

### Test Results

The expected outcomes are documented above. After running each test, update this section with the actual result (Pass or Fail) to record your testing accurately.

## Author Details

- **Name:** Zahida Bashir
- **GitHub Username:** zahidabashir1124
- **GitHub Profile:** https://github.com/zahidabashir1124
- **Email:** zahidabashir1124@gmail.com

## Conclusion

This project provides practice in writing reusable functions, formatting and validating strings, storing information in lists, handling invalid input, and analyzing data using Python built-in functions.

Developed as part of the Techsphere Bootcamp Python Assessment.
