# Integrated Mathematical Number System functions
# This program provides a wide array of mathematical tools and sequence generators.

# 1. Factorial Function
def factorial(n):
    if n < 0:
        return "Factorial not defined for negative numbers."
    if n == 0:
        return 1

    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


# 2. Prime Check Function
def is_prime(n):
    if n <= 1:
        return False
    if n == 2:
        return True

    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


# 3. Fibonacci Function (returns nth Fibonacci number)
def fibonacci(n):
    if n < 0:
        return "Fibonacci not defined for negative numbers."
    if n == 0:
        return 0
    if n == 1:
        return 1

    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


# 4. Sum of Digits Function
def sum_of_digits(n):
    n = abs(n)  # Handle negative numbers
    total = 0
    while n > 0:
        total += n % 10
        n //= 10
    return total


# 5. Reverse Number Function
def reverse_number(n):
    negative = n < 0
    n = abs(n)
    reversed_num = 0

    while n > 0:
        reversed_num = reversed_num * 10 + (n % 10)
        n //= 10

    return -reversed_num if negative else reversed_num


# 6. Armstrong Number Check
def is_armstrong(n):
    digits = str(abs(n))
    power = len(digits)
    total = 0

    for digit in digits:
        total += int(digit) ** power

    return total == abs(n)


# 7. Greatest Common Divisor (Euclidean Algorithm)
def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return abs(a)


# 8. Least Common Multiple
def lcm(a, b):
    if a == 0 or b == 0:
        return 0
    return abs(a * b) // gcd(a, b)


# 9. Perfect Number Check
def is_perfect_number(n):
    if n <= 1:
        return False

    divisor_sum = 0
    for i in range(1, n):
        if n % i == 0:
            divisor_sum += i

    return divisor_sum == n


# 10. Menu Function to Test All Operations
def math_menu():
    try:
        while True:
            print("\n=== Number System Functions Menu ===")
            print("1. Factorial")
            print("2. Prime Check")
            print("3. Fibonacci (nth term)")
            print("4. Sum of Digits")
            print("5. Reverse Number")
            print("6. Armstrong Number Check")
            print("7. GCD")
            print("8. LCM")
            print("9. Perfect Number Check")
            print("10. Exit")

            choice = input("Choose an option (1-10): ")

            if choice == "10":
                print("Exiting program. Goodbye!")
                break

            if choice in ["1", "2", "3", "4", "5", "6", "9"]:
                n = int(input("Enter a number: "))

                if choice == "1":
                    print("Factorial:", factorial(n))

                elif choice == "2":
                    print("Is Prime:", is_prime(n))

                elif choice == "3":
                    print("Fibonacci:", fibonacci(n))

                elif choice == "4":
                    print("Sum of digits:", sum_of_digits(n))

                elif choice == "5":
                    print("Reversed number:", reverse_number(n))

                elif choice == "6":
                    print("Is Armstrong:", is_armstrong(n))

                elif choice == "9":
                    print("Is Perfect Number:", is_perfect_number(n))

            elif choice in ["7", "8"]:
                a = int(input("Enter first number: "))
                b = int(input("Enter second number: "))

                if choice == "7":
                    print("GCD:", gcd(a, b))

                elif choice == "8":
                    print("LCM:", lcm(a, b))

            else:
                print("Invalid choice. Please select between 1 and 10.")

    except ValueError:
        print("Error: Please enter valid integer values.")
    except Exception as error:
        print("Something went wrong:", error)


# Run the menu
math_menu()