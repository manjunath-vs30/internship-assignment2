# Question 6: Grade Calculator
# This program takes marks for 5 subjects, calculates total, percentage,assigns a grade, and determines whether the student passed or failed.

def grade_calculator():
    try:
        print("=== Grade Calculator ===")

        subject_marks = []  # This list will store marks of all 5 subjects

        # Taking input for 5 subjects using a loop
        for subject_number in range(1, 6):
            marks = float(input(f"Enter marks for Subject {subject_number} (out of 100): "))

            # Validate marks range
            if marks < 0 or marks > 100:
                print("Error: Marks must be between 0 and 100.")
                return

            subject_marks.append(marks)

        # Displaying marks entered
        print("\nMarks in each subject:")
        for index, marks in enumerate(subject_marks, start=1):
            print(f"Subject {index}: {marks}")

        # Calculating total marks out of 500
        total_marks = sum(subject_marks)

        # Calculating percentage
        percentage = (total_marks / 500) * 100

        # Determining grade based on percentage
        if 90 <= percentage <= 100:
            grade = "A+ (Outstanding)"
        elif 80 <= percentage < 90:
            grade = "A (Excellent)"
        elif 70 <= percentage < 80:
            grade = "B (Good)"
        elif 60 <= percentage < 70:
            grade = "C (Average)"
        elif 50 <= percentage < 60:
            grade = "D (Pass)"
        else:
            grade = "F (Fail)"

        # Checking pass/fail condition
        # Student must score at least 40 in all subjects
        if all(marks >= 40 for marks in subject_marks):
            result = "Pass"
        else:
            result = "Fail"

        # Displaying final results
        print("\n=== RESULT SUMMARY ===")
        print(f"Total Marks: {total_marks} / 500")
        print(f"Percentage: {percentage:.2f}%")
        print(f"Grade: {grade}")
        print(f"Result: {result}")

    except ValueError:
        # Handles cases where user enters invalid data (like text instead of numbers)
        print("Error: Please enter valid numeric marks only.")
    except Exception as error:
        # Handles any unexpected runtime errors
        print("Something went wrong:", error)


# Run the program
grade_calculator()