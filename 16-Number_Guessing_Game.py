# Mystery Number Guessing Game
# This program generates a random number and challenges the user to guess it within 7 attempts

import random

def number_guessing_game():
    try:
        best_score = None  # This will store the minimum attempts used across games

        while True:
            print("\n=== Number Guessing Game ===")
            print("I have selected a number between 1 and 100.")
            print("You have 7 attempts to guess it.")

            # Computer selects a random number
            secret_number = random.randint(1, 100)

            max_attempts = 7
            attempts_used = 0
            guessed_correctly = False

            # Loop for 7 attempts
            while attempts_used < max_attempts:
                guess = int(input("\nEnter your guess: "))
                attempts_used += 1
                attempts_remaining = max_attempts - attempts_used

                # Validate guess range
                if guess < 1 or guess > 100:
                    print("Please enter a number between 1 and 100.")
                    attempts_used -= 1  # Do not count invalid attempts
                    continue

                # If guess is correct
                if guess == secret_number:
                    print(f"Congratulations! You guessed it in {attempts_used} attempts.")
                    guessed_correctly = True

                    # Update best score if needed
                    if best_score is None or attempts_used < best_score:
                        best_score = attempts_used
                        print("🎉 New Best Score!")

                    break

                # If guess is too low
                elif guess < secret_number:
                    print("Too low!")

                # If guess is too high
                else:
                    print("Too high!")

                # Bonus hint if guess is within 5 of the number
                if abs(guess - secret_number) <= 5:
                    print("Hint: You are very close! (within 5)")

                print(f"Attempts remaining: {attempts_remaining}")

            # If user failed to guess in 7 attempts
            if not guessed_correctly:
                print(f"\nGame Over! The correct number was {secret_number}.")

            # Display best score if available
            if best_score is not None:
                print(f"Best Score (minimum attempts): {best_score}")

            # Ask if user wants to play again
            play_again = input("\nDo you want to play again? (yes/no): ").lower()
            if play_again != "yes":
                print("Thank you for playing! Goodbye!")
                break

    except ValueError:
        # Handles invalid numeric input
        print("Error: Please enter valid integer values.")
    except Exception as error:
        # Handles unexpected runtime errors
        print("Something went wrong:", error)


# Run the game
number_guessing_game()
