# Question 5: Bill Splitter
# This program calculates the final restaurant bill including tax and tip, and then splits the total amount equally among the given number of people.

def bill_splitter():
    try:
        # Taking total bill amount as float (to allow decimal values)
        total_bill = float(input("Enter total bill: ₹"))

        # Taking number of people as integer
        number_of_people = int(input("Number of people: "))

        # Taking tax and tip percentages
        tax_percentage = float(input("Tax percentage: "))
        tip_percentage = float(input("Tip percentage: "))

        # Basic input validations
        if total_bill < 0:
            print("Error: Bill amount cannot be negative.")
            return

        if number_of_people <= 0:
            print("Error: Number of people must be at least 1.")
            return

        if tax_percentage < 0 or tip_percentage < 0:
            print("Error: Tax and Tip percentages cannot be negative.")
            return

        # Subtotal is the original bill amount before tax and tip
        subtotal = total_bill

        # Calculating tax amount
        tax_amount = (subtotal * tax_percentage) / 100

        # Bill amount after adding tax
        bill_after_tax = subtotal + tax_amount

        # Calculating tip based on amount after tax
        tip_amount = (bill_after_tax * tip_percentage) / 100

        # Final total bill after adding tip
        final_total = bill_after_tax + tip_amount

        # Amount each person has to pay
        amount_per_person = final_total / number_of_people

        # Displaying formatted output
        print("\n=== BILL BREAKDOWN ===")
        print(f"Subtotal:     ₹{subtotal:.2f}")
        print(f"Tax ({tax_percentage}%):    ₹{tax_amount:.2f}")
        print(f"After tax:    ₹{bill_after_tax:.2f}")
        print(f"Tip ({tip_percentage}%):    ₹{tip_amount:.2f}")
        print(f"Total:        ₹{final_total:.2f}")
        print(f"Per person:   ₹{amount_per_person:.2f}")

    except ValueError:
        # Handles invalid numeric inputs like letters instead of numbers
        print("Error: Please enter valid numeric values.")
    except Exception as error:
        # Handles any unexpected runtime errors
        print("An unexpected error occurred:", error)


# Calling the function to run the program
bill_splitter()