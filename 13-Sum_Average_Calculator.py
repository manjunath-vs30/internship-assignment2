# Statistical Sum and Average Calculator
# This program calculates the sum, average, maximum, and minimum values of a user-provided list.

def sum_and_average_calculator():
    try:
        print("=== Sum and Average Calculator ===")

        # Asking user how many numbers they want to enter
        count = int(input("How many numbers? "))

        # The count must be positive
        if count <= 0:
            print("You must enter at least one number.")
            return

        numbers_list = []  # This list will store all entered numbers

        # Taking input numbers one by one using a loop
        for i in range(1, count + 1):
            number = float(input(f"Enter number {i}: "))
            numbers_list.append(number)

        # Calculating total sum using built-in sum() function
        total_sum = sum(numbers_list)

        # Calculating average
        average = total_sum / count

        # Finding maximum and minimum values
        maximum_number = max(numbers_list)
        minimum_number = min(numbers_list)

        # Displaying final results
        print("\n=== RESULTS ===")
        print(f"Sum: {total_sum}")
        print(f"Average: {average}")
        print(f"Maximum: {maximum_number}")
        print(f"Minimum: {minimum_number}")

    except ValueError:
        # This handles cases where user enters invalid numeric input
        print("Error: Please enter valid numeric values.")
    except Exception as error:
        # This catches any unexpected errors
        print("Something went wrong:", error)


# Run the program
sum_and_average_calculator()