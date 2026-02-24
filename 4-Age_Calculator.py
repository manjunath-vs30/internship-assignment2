# Age Calculator
# This program calculates a person's age in different formats.
# It also includes a bonus option for exact age calculation using full birth date.

from datetime import datetime

def age_calculator():
    try:
        # Get the current date and time from the system
        current_date = datetime.now()

        # Ask user whether they want precise calculation
        choice = input("Do you want to enter full birth date? (yes/no): ").lower()

        if choice == "yes":
            # Taking full birth date input from the user
            birth_day = int(input("Enter birth day (1-31): "))
            birth_month = int(input("Enter birth month (1-12): "))
            birth_year = int(input("Enter birth year (e.g., 2003): "))

            # Creating a date object using user input
            birth_date = datetime(birth_year, birth_month, birth_day)

            # Calculating exact difference between today and birth date
            age_difference = current_date - birth_date

            # Exact age in years (approximate year division)
            current_age = age_difference.days // 365

            # Total days lived (precise)
            total_days = age_difference.days

        else:
            # Taking only birth year from user
            birth_year = int(input("Enter your birth year (e.g., 2003): "))

            # Basic validation to prevent unrealistic input
            if birth_year > current_date.year or birth_year < 1900:
                print("Error: Please enter a valid birth year.")
                return

            # Simple age calculation
            current_age = current_date.year - birth_year

            # Approximate total days lived
            total_days = current_age * 365

        # Converting age into different time units
        age_in_months = current_age * 12
        age_in_days = total_days
        age_in_hours = age_in_days * 24
        age_in_minutes = age_in_hours * 60

        # Calculate how many years left to reach 100
        years_until_100 = 100 - current_age

        # Displaying all calculated results
        print("\nCurrent Age:", current_age, "years")
        print("Age in Months:", age_in_months)
        print("Age in Days (approx):", age_in_days)
        print("Age in Hours (approx):", age_in_hours)
        print("Age in Minutes (approx):", age_in_minutes)
        print("Years until 100:", years_until_100)

    except ValueError:
        # This will handle invalid numeric inputs
        print("Error: Please enter numbers only.")
    except Exception as error:
        # This will catch any unexpected runtime errors
        print("An unexpected error occurred:", error)


# Calling the function to run the program
age_calculator()