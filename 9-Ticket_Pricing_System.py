# Professional Movie Ticket Pricing System
# This program calculates ticket costs based on age and weekend discount policies.

def ticket_pricing_system():
    try:
        print("=== Movie Ticket Pricing System ===")

        # Taking inputs from the user
        age = int(input("Enter age: "))
        day_of_week = input("Enter day of week: ").strip().lower()
        number_of_tickets = int(input("Enter number of tickets: "))

        # Basic validations
        if age < 0:
            print("Error: Age cannot be negative.")
            return

        if number_of_tickets <= 0:
            print("Error: Number of tickets must be at least 1.")
            return

        # Determining base ticket price based on age
        if age < 3:
            base_price = 0
            category = "Free"
        elif 3 <= age <= 12:
            base_price = 150
            category = "Child"
        elif 13 <= age <= 59:
            base_price = 300
            category = "Adult"
        else:  # age 60+
            base_price = 200
            category = "Senior"

        # Calculating subtotal before discount
        subtotal = base_price * number_of_tickets

        # Checking for weekend discount (Friday to Sunday)
        if day_of_week in ["friday", "saturday", "sunday"]:
            discount_rate = 0.20
            discount_amount = subtotal * discount_rate
        elif day_of_week in ["monday", "tuesday", "wednesday", "thursday"]:
            discount_rate = 0
            discount_amount = 0
        else:
            print("Error: Invalid day entered.")
            return

        # Final price after applying discount
        final_amount = subtotal - discount_amount

        # Displaying complete breakdown
        print("\n=== TICKET BILL SUMMARY ===")
        print(f"Category: {category}")
        print(f"Base price per ticket: ₹{base_price:.2f}")
        print(f"Number of tickets: {number_of_tickets}")
        print(f"Subtotal: ₹{subtotal:.2f}")
        print(f"Discount: ₹{discount_amount:.2f}")
        print(f"Total after discount: ₹{final_amount:.2f}")

    except ValueError:
        # Handles invalid numeric inputs
        print("Error: Please enter valid numeric values.")
    except Exception as error:
        # Handles unexpected errors
        print("Something went wrong:", error)


# Run the program
ticket_pricing_system()