# Step-by-Step Factorial Calculator
# This program calculates the factorial of a number and shows the multiplication process.

def factorial_calculator():
    try:
        print("=== Factorial Calculator ===")

        # Taking integer input from the user
        number = int(input("Enter a number: "))

        # Factorial is not defined for negative numbers
        if number < 0:
            print("Factorial is not defined for negative numbers.")
            return

        # Special case: 0! is defined as 1
        if number == 0:
            print("0! = 1")
            return

        # Initialize factorial result as 1
        factorial_result = 1

        # This list will store the step-by-step numbers for display
        steps = []

        # Using loop to calculate factorial
        # We multiply from the number down to 1
        for i in range(number, 0, -1):
            factorial_result *= i
            steps.append(str(i))

        # Creating a readable multiplication string
        step_by_step_expression = " × ".join(steps)

        # Displaying final result in required format
        print(f"{number}! = {step_by_step_expression} = {factorial_result}")

    except ValueError:
        # Handles invalid input (like text instead of integer)
        print("Error: Please enter a valid integer.")
    except Exception as error:
        # Handles unexpected runtime errors
        print("Something went wrong:", error)


# Run the program
factorial_calculator()