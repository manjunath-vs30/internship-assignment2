# Prime Number Utility Tool
# This program identifies individual prime numbers and lists primes within a specified range.

def prime_number_checker():
    try:
        print("=== Prime Number Checker ===")

        # ---------------- PART 1 ----------------
        # Taking input for single number check
        number = int(input("Enter a number: "))

        # Handling special cases first
        if number < 0:
            print(f"{number} is NOT a prime number (negative numbers cannot be prime).")
        elif number == 0 or number == 1:
            print(f"{number} is NOT a prime number (prime numbers must be greater than 1).")
        elif number == 2:
            # 2 is the only even prime number
            print("2 is a PRIME number.")
        else:
            # Assume number is prime initially
            is_prime = True

            # We only need to check divisibility up to square root of the number
            # This improves efficiency
            for i in range(2, int(number ** 0.5) + 1):
                if number % i == 0:
                    is_prime = False
                    break

            if is_prime:
                print(f"{number} is a PRIME number.")
            else:
                print(f"{number} is NOT a prime number.")

        # ---------------- PART 2 ----------------
        print("\n=== Find Prime Numbers in a Range ===")

        start_range = int(input("Enter start range: "))
        end_range = int(input("Enter end range: "))

        # Validating range
        if start_range > end_range:
            print("Invalid range. Start range must be less than or equal to end range.")
            return

        prime_numbers = []  # List to store all prime numbers in range

        # Loop through each number in the given range
        for num in range(start_range, end_range + 1):

            # Prime numbers must be greater than 1
            if num > 1:
                is_prime = True

                # Check divisibility
                for i in range(2, int(num ** 0.5) + 1):
                    if num % i == 0:
                        is_prime = False
                        break

                if is_prime:
                    prime_numbers.append(num)

        # Displaying result
        if prime_numbers:
            print("Prime numbers:", ", ".join(map(str, prime_numbers)))
        else:
            print("No prime numbers found in the given range.")

    except ValueError:
        # Handles invalid numeric input
        print("Error: Please enter valid integer values.")
    except Exception as error:
        # Handles unexpected errors
        print("Something went wrong:", error)


# Run the program
prime_number_checker()