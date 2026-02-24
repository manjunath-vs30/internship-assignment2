# Leap Year Checking Tool
# This program determines if a given year is a leap year based on divisibility rules

def leap_year_checker():
    try:
        print("=== Leap Year Checker ===")

        # Taking year input from the user
        year = int(input("Enter a year: "))

        # Basic validation to avoid negative or unrealistic years
        if year <= 0:
            print("Error: Please enter a valid positive year.")
            return

        # Checking leap year conditions step-by-step for clarity
        if (year % 4 == 0) and (year % 100 != 0 or year % 400 == 0):
            is_leap = True
        else:
            is_leap = False

        # Displaying result with proper explanation
        print(f"\nYear Entered: {year}")

        if is_leap:
            # Explaining why it is a leap year
            if year % 400 == 0:
                reason = "It is divisible by 400."
            elif year % 4 == 0 and year % 100 != 0:
                reason = "It is divisible by 4 and not divisible by 100."
            else:
                reason = "It satisfies leap year conditions."

            print("Result: Leap Year")
            print("Reason:", reason)

        else:
            # Explaining why it is NOT a leap year
            if year % 4 != 0:
                reason = "It is not divisible by 4."
            elif year % 100 == 0 and year % 400 != 0:
                reason = "It is divisible by 100 but not divisible by 400."
            else:
                reason = "It does not satisfy leap year conditions."

            print("Result: NOT a Leap Year")
            print("Reason:", reason)

    except ValueError:
        # Handles invalid input like text instead of numbers
        print("Error: Please enter a valid numeric year.")
    except Exception as error:
        # Handles unexpected runtime errors
        print("Something went wrong:", error)


# Run the program
leap_year_checker()