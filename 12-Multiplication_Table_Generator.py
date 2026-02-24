# Dynamic Multiplication Table Generator
# This program creates tables for specific numbers and a full 1-10 reference grid

def multiplication_table_generator():
    try:
        print("=== Multiplication Table Generator ===")

        # Asking user for the base number
        number = int(input("Enter number: "))

        # Asking user for the range (end value)
        end_range = int(input("Enter range (end): "))

        # Basic validation to avoid zero or negative ranges
        if end_range <= 0:
            print("Range must be greater than 0.")
            return

        print(f"\nMultiplication Table of {number}")

        # Generating table from 1 to given range
        for i in range(1, end_range + 1):
            result = number * i
            print(f"{number} x {i} = {result}")

        # -------- BONUS SECTION --------
        # Asking user if they want full table 1-10
        bonus_choice = input("\nDo you want the full 1-10 multiplication grid? (yes/no): ").lower()

        if bonus_choice == "yes":
            print("\nFull Multiplication Table (1 to 10)\n")

            # Printing header row
            print("    ", end="")
            for i in range(1, 11):
                print(f"{i:4}", end="")
            print()

            print("-" * 44)

            # Printing grid format table
            for row in range(1, 11):
                print(f"{row:2} |", end="")  # Row label
                for col in range(1, 11):
                    print(f"{row * col:4}", end="")
                print()

    except ValueError:
        # Handles invalid numeric input
        print("Error: Please enter valid integer values.")
    except Exception as error:
        # Handles unexpected runtime errors
        print("Something went wrong:", error)


# Run the program
multiplication_table_generator()