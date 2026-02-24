# Simulated Automated Teller Machine (ATM)
# This program simulates basic banking operations like balance check, deposit, and withdrawal.

def atm_simulator():
    try:
        # Setting initial account balance
        balance = 10000.0

        # Minimum balance rule (must remain after withdrawal)
        minimum_balance_required = 500.0

        # Running the ATM in a loop so user can perform multiple transactions
        while True:

            # Displaying the ATM menu
            print("\n=== ATM SIMULATOR ===")
            print("1. Check Balance")
            print("2. Deposit")
            print("3. Withdraw")
            print("4. Exit")

            # Taking user menu choice
            user_choice = input("Enter choice: ")

            # ---------------- CHECK BALANCE ----------------
            if user_choice == "1":
                # Simply display the current balance
                print(f"Current balance: ₹{balance:.2f}")

            # ---------------- DEPOSIT MONEY ----------------
            elif user_choice == "2":
                # Asking user how much they want to deposit
                deposit_amount = float(input("Enter amount to deposit: ₹"))

                # Validating deposit amount (cannot deposit zero or negative)
                if deposit_amount <= 0:
                    print("Deposit amount must be greater than zero.")
                else:
                    # Adding deposit amount to balance
                    balance += deposit_amount
                    print("Deposit successful!")
                    print(f"Updated balance: ₹{balance:.2f}")

            # ---------------- WITHDRAW MONEY ----------------
            elif user_choice == "3":
                # Asking user how much they want to withdraw
                withdraw_amount = float(input("Enter amount to withdraw: ₹"))

                # Withdrawal amount must be positive
                if withdraw_amount <= 0:
                    print("Withdrawal amount must be greater than zero.")

                # Cannot withdraw more than current balance
                elif withdraw_amount > balance:
                    print("Insufficient balance. Transaction failed.")

                # Ensuring minimum balance rule is maintained
                elif (balance - withdraw_amount) < minimum_balance_required:
                    print(f"Transaction denied. Minimum balance of ₹{minimum_balance_required:.2f} must remain in the account.")

                else:
                    # If all conditions are satisfied, proceed with withdrawal
                    balance -= withdraw_amount
                    print("Withdrawal successful!")
                    print(f"New balance: ₹{balance:.2f}")

            # ---------------- EXIT ATM ----------------
            elif user_choice == "4":
                print("Thank you for using the ATM. Goodbye!")
                break  # Exit the loop and end program

            # ---------------- INVALID OPTION ----------------
            else:
                # Handles invalid menu selections
                print("Invalid choice. Please select a valid option (1-4).")

    except ValueError:
        # This error occurs if the user enters text instead of numbers
        print("Error: Please enter valid numeric values.")
    except Exception as error:
        # This catches any unexpected errors and prevents crash
        print("Something went wrong:", error)


# Calling the function to start the ATM simulation
atm_simulator()