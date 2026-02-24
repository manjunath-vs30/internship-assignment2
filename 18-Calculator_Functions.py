# Professional Modular Calculator Functions
# This program implements arithmetic operations as discrete functions for scalability and clarity.

# ---------------- Basic Operation Functions ----------------

def add(a, b):
    # Returns sum of two numbers
    return a + b

def subtract(a, b):
    # Returns difference of two numbers
    return a - b

def multiply(a, b):
    # Returns product of two numbers
    return a * b

def divide(a, b):
    # Handles division and checks for division by zero
    if b == 0:
        return "Error: Division by zero is not allowed."
    return a / b

def modulus(a, b):
    # Returns remainder of division
    if b == 0:
        return "Error: Division by zero is not allowed."
    return a % b

def power(a, b):
    # Returns a raised to the power b
    return a ** b

# ---------------- Main Calculator Function ----------------

def calculator():
    try:
        while True:
            # Displaying menu options
            print("\n=== Simple Calculator ===")
            print("1. Add")
            print("2. Subtract")
            print("3. Multiply")
            print("4. Divide")
            print("5. Modulus")
            print("6. Power")
            print("7. Exit")

            choice = input("Choose an option (1-7): ")

            # Exit condition
            if choice == "7":
                print("Exiting calculator. Goodbye!")
                break

            # Taking numeric inputs
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))

            # Calling appropriate function based on choice
            if choice == "1":
                result = add(a, b)
            elif choice == "2":
                result = subtract(a, b)
            elif choice == "3":
                result = multiply(a, b)
            elif choice == "4":
                result = divide(a, b)
            elif choice == "5":
                result = modulus(a, b)
            elif choice == "6":
                result = power(a, b)
            else:
                print("Invalid choice. Please select between 1 and 7.")
                continue

            # Displaying result
            print("Result:", result)

    except ValueError:
        # Handles invalid numeric input
        print("Error: Please enter valid numeric values.")
    except Exception as error:
        # Handles unexpected errors
        print("Something went wrong:", error)


# Start the calculator
calculator()