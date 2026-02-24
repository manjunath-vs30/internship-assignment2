# Palindrome Verification Suite
# This program checks if a string or number reads the same forwards and backwards.

def palindrome_checker():
    try:
        print("=== Palindrome Checker ===")

        # Taking input as string so it works for both words and numbers
        user_input = input("Enter word/number: ")

        # Remove leading/trailing spaces
        cleaned_input = user_input.strip()

        # If input is empty after stripping spaces
        if cleaned_input == "":
            print("Input cannot be empty.")
            return

        # For palindrome checking:
        # Convert to lowercase so case differences do not affect result
        processed_input = cleaned_input.lower()

        # Reverse the processed string using slicing
        reversed_input = processed_input[::-1]

        # Displaying original and reversed values
        print("\nOriginal:", cleaned_input)
        print("Reversed:", reversed_input)

        # Step-by-step explanation
        print("\nChecking if original (lowercase) equals reversed...")

        if processed_input == reversed_input:
            print("Result: PALINDROME")
        else:
            print("Result: NOT A PALINDROME")

    except Exception as error:
        # Handles unexpected runtime errors
        print("Something went wrong:", error)


# Run the program
palindrome_checker()