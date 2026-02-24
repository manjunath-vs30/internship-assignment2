# Question 7: Temperature Converter
# This program provides a menu-based temperature conversion system.
# The user can choose different conversion options until they decide to exit.

def temperature_converter():
    try:
        while True:
            # Displaying menu options
            print("\n=== Temperature Converter ===")
            print("1. Celsius to Fahrenheit")
            print("2. Fahrenheit to Celsius")
            print("3. Celsius to Kelvin")
            print("4. Kelvin to Celsius")
            print("5. Fahrenheit to Kelvin")
            print("6. Kelvin to Fahrenheit")
            print("7. Exit")

            # Taking user choice
            choice = input("Choose an option (1-7): ")

            # Exit condition
            if choice == "7":
                print("Exiting program. Thank you!")
                break

            # Taking temperature input
            temperature = float(input("Enter temperature value: "))

            # Performing conversions based on user choice
            if choice == "1":
                # Celsius to Fahrenheit
                result = (temperature * 9/5) + 32
                print(f"{temperature}°C = {result:.2f}°F")

            elif choice == "2":
                # Fahrenheit to Celsius
                result = (temperature - 32) * 5/9
                print(f"{temperature}°F = {result:.2f}°C")

            elif choice == "3":
                # Celsius to Kelvin
                result = temperature + 273.15
                print(f"{temperature}°C = {result:.2f} K")

            elif choice == "4":
                # Kelvin to Celsius
                result = temperature - 273.15
                print(f"{temperature} K = {result:.2f}°C")

            elif choice == "5":
                # Fahrenheit to Kelvin
                result = (temperature - 32) * 5/9 + 273.15
                print(f"{temperature}°F = {result:.2f} K")

            elif choice == "6":
                # Kelvin to Fahrenheit
                result = (temperature - 273.15) * 9/5 + 32
                print(f"{temperature} K = {result:.2f}°F")

            else:
                # Handles invalid menu choice
                print("Invalid option. Please choose between 1 and 7.")

    except ValueError:
        # Handles non-numeric temperature input
        print("Error: Please enter a valid numeric temperature.")
    except Exception as error:
        # Handles unexpected runtime errors
        print("Something went wrong:", error)


# Run the program
temperature_converter()