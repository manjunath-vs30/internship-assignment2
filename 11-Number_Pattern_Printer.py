# Number Pattern Printer Application
# This program generates four distinct numerical patterns based on user choice and desired height.

def number_pattern_printer():
    try:
        while True:
            # Displaying pattern menu
            print("\n=== Number Pattern Printer ===")
            print("1. Pattern 1 (Increasing sequence)")
            print("2. Pattern 2 (Same number repeated)")
            print("3. Pattern 3 (Reverse decreasing)")
            print("4. Pattern 4 (Number pyramid)")
            print("5. Exit")

            # Taking user choice
            choice = input("Choose a pattern (1-5): ")

            # Exit option
            if choice == "5":
                print("Exiting program. Thank you!")
                break

            # Taking height of the pattern
            height = int(input("Enter height of the pattern: "))

            # Height must be positive
            if height <= 0:
                print("Height must be greater than 0.")
                continue

            print("\nGenerated Pattern:\n")

            # ---------------- Pattern 1 ----------------
          
            if choice == "1":
                for row in range(1, height + 1):
                    for number in range(1, row + 1):
                        print(number, end=" ")
                    print()  # Move to next line

            # ---------------- Pattern 2 ----------------
            
            elif choice == "2":
                for row in range(1, height + 1):
                    for _ in range(row):  # Repeat the same number 'row' times
                        print(row, end=" ")
                    print()

            # ---------------- Pattern 3 ----------------
            
            elif choice == "3":
                for row in range(height, 0, -1):
                    for number in range(row, 0, -1):
                        print(number, end=" ")
                    print()

            # ---------------- Pattern 4 ----------------
           
            elif choice == "4":
                for row in range(1, height + 1):
                    # Print leading spaces to center the pyramid
                    print(" " * (height - row), end="")

                    # Print increasing numbers
                    for num in range(1, row + 1):
                        print(num, end="")

                    # Print decreasing numbers
                    for num in range(row - 1, 0, -1):
                        print(num, end="")

                    print()  # Move to next line

            # Invalid choice handling
            else:
                print("Invalid choice. Please select between 1 and 5.")

    except ValueError:
        # Handles invalid numeric input for height
        print("Error: Please enter valid numeric values.")
    except Exception as error:
        # Handles unexpected errors
        print("Something went wrong:", error)


# Run the program
number_pattern_printer()